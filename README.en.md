<!-- source-language: zh-CN -->
[简体中文](README.md) · [Project-CMCC-M811](https://github.com/Project-CMCC-M811)

# M811 local inputs

**LineageOS 14.1 · LT7423 v1 · Excessive heat remains unexplained. Do not flash.** Run extraction offline on Linux. Supply authorized copies of the original Boot and sparse System images from M811_01.50.00RPS and the matching kernel patch template. Distribution of the template is still under review.

Run from `vendor/cmcc/m811` in the platform checkout with Python 3 and debugfs from e2fsprogs. Set the variables to absolute paths for both images, the template and a new output directory, respectively.

```bash
python3 -B scripts/prepare.py "$BOOT_IMG" "$SYSTEM_IMG" "$PATCH_TEMPLATE" "$OUTPUT_DIR"
```

Keep the output outside all repositories. The build reads QCDT, 10 graphics libraries and 2 firmware files from `m811-build-inputs` beside the platform checkout. See the [checksums](scripts/inputs.sha256). The additional `m811.patch` contains 84 locally extracted temperature data pairs. Keep all outputs local. Never commit or upload them.

OpenAI Codex developed the extractor. OpenAI Codex and DeepSeek Flash contributed to graphics integration. [Apache-2.0](LICENSE) covers original scripts and configuration. Stock inputs and kernel material have separate terms.
