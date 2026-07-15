# image-to-manuscript-vision

一个遵循 Agent Skills 目录格式的“图片转文稿”技能，面向中文书页照片、扫描页和截图。

它强调：

- 使用模型原生视觉能力逐页转写；
- 默认完全禁止 OCR；
- 页面台账、两遍复核和存疑标记；
- 输出忠实稿、整理稿和存疑清单；
- 不虚报准确率，不隐瞒识别方式。

## 目录

```text
image-to-manuscript-vision/
├── SKILL.md
├── README.md
├── assets/
│   └── transcription-ledger.md
├── references/
│   └── quality-checklist.md
└── scripts/
    ├── inventory_images.py
    └── check_manuscript.py
```

## 安装

### Codex

把整个目录复制到：

```bash
mkdir -p ~/.agents/skills
cp -R image-to-manuscript-vision ~/.agents/skills/
```

项目内使用时，也可放在项目的：

```text
.agents/skills/image-to-manuscript-vision/
```

### Claude Code

把整个目录复制到：

```bash
mkdir -p ~/.claude/skills
cp -R image-to-manuscript-vision ~/.claude/skills/
```

项目内使用时，也可放在：

```text
.claude/skills/image-to-manuscript-vision/
```

## 调用示例

Codex：

```text
$image-to-manuscript-vision 把当前目录中的书页照片按顺序转成忠实稿和整理稿，不要使用 OCR。
```

Claude Code：

```text
/image-to-manuscript-vision 把这些图片逐页转成中文文稿，并输出存疑清单。
```

也可以自然语言触发：

```text
请直接看图识别这些书页，逐页转成 TXT 和 Word，不使用 OCR。
```

## 说明

`scripts/` 中的脚本只负责文件清单、尺寸、字数和存疑标记统计，不包含任何文字识别功能。

## 许可证

本项目采用 [MIT License](LICENSE)。
