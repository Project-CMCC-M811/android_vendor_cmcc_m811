<!-- source-language: zh-CN -->
[English](README.en.md) · [Project-CMCC-M811](https://github.com/Project-CMCC-M811)

# M811 本地输入

**LineageOS 14.1 · LT7423 v1 · 异常温升未查明，请勿刷写。** 仅在 Linux 主机离线提取。请自行准备有权使用的 M811_01.50.00RPS 原始 Boot 和稀疏 System。

在平台的 `vendor/cmcc/m811` 目录中运行。使用 Python 3 和 e2fsprogs 的 debugfs。以下变量依次指向两份镜像和全新输出目录的绝对路径。

```bash
python3 -B scripts/prepare.py "$BOOT_IMG" "$SYSTEM_IMG" "$OUTPUT_DIR"
```

输出目录须位于所有仓库外。构建配置从平台同级的 `m811-build-inputs` 读取 QCDT、10 个图形库和 2 个固件，见[校验清单](scripts/inputs.sha256)。另生成的 `kernel/m811-thermistor.inc` 含 84 对本地提取的温度数据。所有输出仅供本机使用，不得提交或上传。原厂组件的再分发权限尚未核清。

OpenAI Codex 负责提取工具，OpenAI Codex 与 DeepSeek Flash 参与图形配置。[Apache-2.0](LICENSE) 适用于原创脚本和配置，原厂输入与内核材料另受各自条款约束。

配套公开后的入口 · [14.1 状态](https://github.com/Project-CMCC-M811/LineageOS/blob/main/versions/14.1/README.md) · [构建说明](https://github.com/Project-CMCC-M811/LineageOS/blob/main/versions/14.1/BUILD.md)
