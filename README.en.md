<!-- source-language: zh-CN -->
[简体中文](README.md) · [Project-CMCC-M811](https://github.com/Project-CMCC-M811)

# M811 local inputs

**LineageOS 14.1 · LT7423 v1 · Excessive heat remains unexplained. Do not flash.** Run extraction offline on Linux. Supply authorized copies of the original Boot and sparse System images from M811_01.50.00RPS.

Run from `vendor/cmcc/m811` in the platform checkout with Python 3 and debugfs from e2fsprogs. Set the variables to absolute paths for both images and a new output directory, respectively.

```bash
python3 -B scripts/prepare.py "$BOOT_IMG" "$SYSTEM_IMG" "$OUTPUT_DIR"
```

Keep the output outside all repositories. The build reads QCDT, 10 graphics libraries and 2 firmware files from `m811-build-inputs` beside the platform checkout. See the [checksums](scripts/inputs.sha256). The additional `kernel/m811-thermistor.inc` contains 84 locally extracted temperature data pairs. Keep all outputs local. Never commit or upload them. Redistribution rights remain unverified.

OpenAI Codex developed the extractor. OpenAI Codex and DeepSeek Flash contributed to graphics integration. [Apache-2.0](LICENSE) covers original scripts and configuration. Stock inputs and kernel material have separate terms.

Planned links for the coordinated release · [14.1 status](https://github.com/Project-CMCC-M811/LineageOS/blob/main/versions/14.1/README.en.md) · [Build notes](https://github.com/Project-CMCC-M811/LineageOS/blob/main/versions/14.1/BUILD.en.md)
