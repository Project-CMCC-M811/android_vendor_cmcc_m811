<!-- source-language: zh-CN -->
[简体中文](README.md) · [Project-CMCC-M811](https://github.com/Project-CMCC-M811) · [14.1 status](https://github.com/Project-CMCC-M811/LineageOS/blob/main/versions/14.1/README.en.md) · [Build notes](https://github.com/Project-CMCC-M811/LineageOS/blob/main/versions/14.1/BUILD.en.md)

# CMCC M811 · Stock file extractor

**Experimental LineageOS 14.1 sources. Severe heat on an LT7423 V1 unit remains unexplained. Do not flash.**

This repository provides the [offline extractor](scripts/prepare.py), [checksums](scripts/inputs.sha256) and [build configuration](m811-vendor.mk). Supply your own authorized `M811_01.50.00RPS` stock files.

## Before extraction

Use Linux with Python 3 and e2fsprogs (including `debugfs`). In the platform’s `vendor/cmcc/m811` directory, set the following variables to absolute paths.

| Variable | Expected value |
|---|---|
| `BOOT_IMG` | Original Boot image |
| `SYSTEM_IMG` | Original sparse System image |
| `OUTPUT_DIR` | `m811-build-inputs` beside the platform checkout. Its parent must exist. The output directory must be new and outside all Git repositories. |

```bash
python3 -B scripts/prepare.py "$BOOT_IMG" "$SYSTEM_IMG" "$OUTPUT_DIR"
```

## Local outputs

QCDT, 10 graphics libraries, 2 firmware files and a thermistor table with 84 data pairs in `kernel/m811-thermistor.inc`. Redistribution rights remain unverified. Keep all outputs local. Never commit or upload them.

OpenAI Codex developed the extractor and worked on graphics integration with DeepSeek Flash. [Apache-2.0](LICENSE) covers original scripts and configuration. Stock inputs and kernel material have separate terms.
