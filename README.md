<!-- source-language: zh-CN -->
[English](README.en.md) · [Project-CMCC-M811](https://github.com/Project-CMCC-M811) · [14.1 状态](https://github.com/Project-CMCC-M811/LineageOS/blob/main/versions/14.1/README.md) · [构建说明](https://github.com/Project-CMCC-M811/LineageOS/blob/main/versions/14.1/BUILD.md)

# CMCC M811 · 原厂组件提取工具

**LineageOS 14.1 实验源码。LT7423 V1 样机异常温升未查明，请勿刷写。**

本仓提供[离线提取脚本](scripts/prepare.py)、[校验清单](scripts/inputs.sha256)和[构建配置](m811-vendor.mk)。原厂文件需自行准备。请只使用您有权使用的 `M811_01.50.00RPS` 材料。

## 提取前

在 Linux 上安装 Python 3 和 e2fsprogs（含 `debugfs`）。进入平台树的 `vendor/cmcc/m811`，将下列变量设为绝对路径。

| 变量 | 期望内容 |
|---|---|
| `BOOT_IMG` | 原厂 Boot 镜像 |
| `SYSTEM_IMG` | 原厂稀疏 System 镜像 |
| `OUTPUT_DIR` | 平台目录同级的 `m811-build-inputs`。父目录须存在，输出目录尚未创建且位于所有 Git 仓库外。 |

```bash
python3 -B scripts/prepare.py "$BOOT_IMG" "$SYSTEM_IMG" "$OUTPUT_DIR"
```

## 本地输出

QCDT、10 个图形库、2 个固件和含 84 对数据的温度表 `kernel/m811-thermistor.inc`。再分发权限尚未核清，所有输出仅供本机使用，勿提交或上传。

OpenAI Codex 编写提取工具，与 DeepSeek Flash 共同参与图形配置。[Apache-2.0](LICENSE) 适用于原创脚本和配置。原厂输入及内核材料另受各自条款约束。
