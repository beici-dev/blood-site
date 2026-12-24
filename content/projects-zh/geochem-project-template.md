---
title: geochem-project-template
tagline: "地球化学项目模板：从第一次提交就有结构、测试与来源说明。"
repo: https://github.com/beici-dev/geochem-project-template
status: toolkit
language: Python
topics: [template, project-layout]
order: 10
tests: 3
---

## 它解决什么问题

新项目常常从一个散文件夹开始，代价在后期才付：分析要复现、要交给别人。模板在第一次提交时就给出统一结构、测试、来源说明和可复现入口，并内置两条规则：

1. 每个数字都能追溯到 `results/`。
2. 每张图都能由 `make figures` 重画。

## 使用

```bash
python3 create_project.py my-project
# 或指定目录
python3 create_project.py my-project ~/work/my-project
```

生成的项目含 `README.md`、`CITATION.cff`、`LICENSE`、`environment.yml`、带 `test / figures / clean` 的 `Makefile`、`data/raw` 与 `data/processed`（附数据字典）、`code/make_figures.py`、`results/`（表与图）、`docs/log.md`、`docs/decisions.md`、冒烟测试与 CI 工作流。随后：

```bash
conda env create -f environment.yml
conda activate my-project
make test
make figures
```

## 应用场景

- 新建数据分析项目的起点。
- 小组协作时统一目录与复现约定。
- 与 beici-core、assay 等共享组件组合使用。

## 边界

- 不是 cookiecutter：零依赖 Python 脚本，读得懂、改得动。
- 不替你选分析流程：`code/` 里只有一个可运行的绘图示例。
- 模板不做科学决策；3 个测试只覆盖模板自身的结构。
