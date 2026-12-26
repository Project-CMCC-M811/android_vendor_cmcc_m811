# SPDX-License-Identifier: Apache-2.0
"""Extract local inputs from verified M811_01.50.00RPS images. OpenAI Codex."""
import hashlib
import os
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import zlib

ROOT = Path(__file__).resolve().parents[1]
SYSTEM_SIZE = 838860800


def check(ok, message):
    if not ok:
        raise SystemExit(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def expand(stream, out):
    """Decode Android sparse v1, checking geometry before writing any payload."""
    header = struct.unpack("<I4H4I", stream.read(28))
    check(header[:6] == (0xed26ff3a, 1, 0, 28, 12, 4096), "Unexpected sparse header")
    bs, blocks, chunks, checksum = header[5:]
    check(0 < blocks * bs <= SYSTEM_SIZE and 0 < chunks <= blocks + 1, "Invalid System geometry")
    total = crc = 0
    for _ in range(chunks):
        kind, _, count, size = struct.unpack("<HHII", stream.read(12))
        if kind == 0xcac4:
            check(count == 0 and size == 16 and stream.read(4) == struct.pack("<I", crc), "Bad CRC")
            continue
        check(0 < count <= blocks - total, "Block overflow")
        total += count
        length = count * bs
        check(size - 12 == {0xcac1: length, 0xcac2: 4, 0xcac3: 0}.get(kind), "Bad chunk")
        if kind == 0xcac2:
            word = stream.read(4)
            check(len(word) == 4, "Short fill")
        while length:
            n = min(length, 1024 * 1024)
            if kind == 0xcac1:
                buf = stream.read(n)
                check(len(buf) == n, "Short payload")
            elif kind == 0xcac2:
                buf = word * (n // 4)
            else:
                buf = bytes(n)
            crc = zlib.crc32(buf, crc)
            if kind == 0xcac3:
                out.seek(n, 1)
            else:
                out.write(buf)
            length -= n
    check(total == blocks and not stream.read(1) and checksum in (0, crc), "Bad size or CRC")
    out.truncate(blocks * bs)
    return blocks * bs


def main():
    check(len(sys.argv) == 5, "Usage: prepare.py BOOT_IMG SYSTEM_IMG PATCH_TEMPLATE OUTPUT_DIR")
    os.umask(0o077)
    boot, system, template = (Path(arg).resolve() for arg in sys.argv[1:4])
    output = Path(sys.argv[4])
    dest = output.resolve()
    check(not output.is_symlink() and not dest.exists() and dest.parent.is_dir()
          and ROOT not in dest.parents
          and not any((parent / ".git").exists() for parent in dest.parents),
          "Choose an unused output directory outside any Git checkout")
    template_bytes = template.read_bytes()
    check(sha(template_bytes) == "15a5d73309897cd2bb5684cc3d8303355064790e15abd92e1e0d9c21ccd918fb",
          "Wrong kernel template")
    manifest = (ROOT / "scripts/inputs.sha256").read_bytes()
    check(sha(manifest) == "cdda1a04e88ad7959d210da460aa944986bd8bf1092c71cbed9cc01cef455ff0", "Wrong input list")
    b = boot.read_bytes()
    check(sha(b) == "c166fbd5d204e581e51fa5344186cc3cb2cebcfa7f17d324338e5ae1a75fd786",
          "Wrong stock Boot")
    kernel = zlib.decompress(b[18359:], 31)
    table = kernel[8627688:8627688 + 84 * 8]
    check(sha(table) == "04c8b654934b2d3f5315fedae6bf2fdfe4b087682eb31564986640fef802413b",
          "Battery data mismatch")
    rows = "".join("+\t{%d,\t%d},\n" % pair for pair in struct.iter_unpack("<ii", table))
    patch = template_bytes.decode("utf-8").replace(
        "@LOCAL_THERMISTOR_ROWS@\n", rows).encode()
    check(sha(patch) == "72df69fe5f3cc7f6bf620d9e3b0b7c6f05417cf229d2cb4f1fa50395ab3cf47c",
          "Unexpected kernel patch")
    k, _, r = struct.unpack_from("<3I", b, 8)
    pos = 2048 * (1 + (k + 2047) // 2048 + (r + 2047) // 2048)
    with TemporaryDirectory(dir=dest.parent) as tmp:
        raw = Path(tmp) / "system.raw"
        with system.open("rb") as src, raw.open("xb") as out:
            h = hashlib.sha256()
            for chunk in iter(lambda: src.read(1048576), b""):
                h.update(chunk)
            check(h.hexdigest() == "7676b0817d1b863a9823826eb08c7f16de75ba46663d4124acf281499b768733",
                  "Wrong stock System")
            src.seek(0)
            check(expand(src, out) == SYSTEM_SIZE, "System size")
        stage = Path(tmp) / "inputs"
        stage.mkdir()
        (stage / "m811.patch").write_bytes(patch)
        for line in manifest.decode("ascii").splitlines():
            expected, name = line.split()
            check(not Path(name).is_absolute() and ".." not in Path(name).parts, "Bad path")
            if name == "qcdt-stock.img":
                data = b[pos:pos + 145408]
            else:
                path = Path(name).relative_to("graphics")
                data = subprocess.check_output(["debugfs", "-R", "cat /" + str(path), raw],
                                               stderr=subprocess.PIPE)
            check(sha(data) == expected, "Input mismatch: " + name)
            target = stage / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
        check(not dest.exists() and not dest.is_symlink(), "Output appeared during extraction")
        stage.rename(dest)
    print("Verified private inputs and kernel patch. Keep them local.")


if __name__ == "__main__":
    main()
