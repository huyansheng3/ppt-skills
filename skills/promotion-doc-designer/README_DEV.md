# 使用说明

## 测试示例脚本

由于 reportlab 库可能未安装，示例脚本 `scripts/create_promotion_pdf.py` 包含了完整的代码示例，但不要求必须能运行。

如需测试，请先安装依赖：

```bash
pip3 install reportlab
```

然后运行：

```bash
python3 scripts/create_promotion_pdf.py
```

## Skill 使用

当 Claude 加载此 skill 时，会获得：

1. 设计原则和布局标准
2. 完整的色彩系统（见 references/color-palette.md）
3. 示例代码参考（见 scripts/create_promotion_pdf.py）

Claude 可以基于这些指南，使用各种工具（reportlab、python-pptx、HTML/CSS 等）生成符合规范的文档。
