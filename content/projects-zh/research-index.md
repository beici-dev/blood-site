---
title: research-index
tagline: "研究问题、仓库、状态与归档标识的可机读索引。"
repo: https://github.com/beici-dev/research-index
status: active
language: Markdown
topics: [index, research]
order: 12
---

## 它解决什么问题

研究问题、数据与产出积累得比记忆快。research-index 把每条记录（标识、问题、状态、相关仓库、DOI、学位论文章节）存为 JSON，并渲染成 Markdown 报告。最易丢的不是代码，而是问题与状态：哪个问题在哪个仓库、卡在哪、投到哪。

## 使用

```bash
./ri add --id assay --question "可验证科研栈" \
    --repo https://github.com/beici-dev/assay \
    --status published --priority P0

./ri update --id assay --doi 10.5281/zenodo.xxxx

./ri list
./ri list --status blocked
./ri report --out INDEX.md
```

默认文件为 `./research-index.json`，可用 `--file` 指定；源码检出运行时需要 `PYTHONPATH=src`。状态取值为 idea / building / published / submitted / merged / blocked / archived，优先级为 P0–P2。

## 应用场景

- 追踪进行中的问题与其对应仓库。
- 查找某份数据集或论文的来源。
- 每学期末复盘的研究看板。

## 边界

- 不是数据库：一致性靠人工维护。
- 不自动同步 GitHub 或 Zenodo，需手动 `add` / `update`。
- 报告是纯 Markdown，不含可视化。
