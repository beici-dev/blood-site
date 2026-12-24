---
title: cd-isotope
tagline: "Cd 双稀释剂约简骨架。"
repo: https://github.com/beici-dev/cd-isotope
status: toolkit
language: Python
topics: [isotopes, cadmium, double-spike]
order: 6
tests: 14
---

## 它解决什么问题

Cd 同位素双稀释剂约简的骨架：把原始比值、稀释剂配比与仪器分馏校正组织成可测试的步骤，而不是一张一次性表格。

## 使用

见仓库 README 的示例与 `tests/`；14 个测试覆盖约简步骤与边界情况。

## 应用场景

- Cd 同位素比值约简的教学与复现。
- 扩展到其他双稀释剂体系时作为骨架。
- 检查约简中的分母、指数与质量偏倚参数。

## 边界

- 是骨架，不是完整的产线约简软件。
- 不包含仪器控制或峰积分。
- 真实样品约简仍需要标准物质与实验室校准。
