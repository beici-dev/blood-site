---
title: li-clay-db
tagline: "碳酸盐黏土型锂矿的文献数据库：每一行都有来源。"
repo: https://github.com/beici-dev/li-clay-db
status: active
language: Python
topics: [lithium, clay, database, literature]
featured: true
order: 2
---

## 它解决什么问题

锂黏土文献里的品位分散在摘要、表格、图件和报告里，单位混用（Li ppm / Li2O wt%），很多数字没有来源。这个库只收录能给出 source 的值，并显式标注证据等级：`abstract` / `table` / `figure` / `report` / `unverified`。

## 数据格式

`data/seed.jsonl` 每行一条记录：

```json
{"deposit": "Thacker Pass", "region": "McDermitt caldera, Nevada", "country": "US",
 "li_ppm": 2900, "evidence": "report", "source": "https://...", "notes": "242 Mt @ 0.29% Li"}
```

字段：`deposit`、`region`、`country`、`material`、`li_ppm`、`li_ppm_max`、`li2o_wt`、`method`、`evidence`、`source`、`notes`。

## 使用

```bash
PYTHONPATH=src python3 -m li_clay_db validate data/seed.jsonl --out data/processed/seed.csv
```

全文工作流：

```bash
# 1) 按 DOI 找开放获取位置（OpenAlex，无需 key）
python3 scripts/find_fulltext.py --seed data/seed.jsonl

# 2) 抓取全文、缓存，并抽取 Li 数值候选
python3 scripts/fulltext.py 10.31035/cg2022054
```

`fulltext.py` 只给候选（行号 + 上下文 + 单位），不自动入库；人工核验后才写进 `seed.jsonl`。

## 应用场景

- 做锂黏土综述时，按证据等级比较不同矿床的品位。
- 为空间预测或机器学习准备带来源与不确定度的 AI-ready 数据集。
- 把“摘要级数字”和“表格级数字”分开，避免在论文里混用。
- 检查 Li2O 与 Li 的换算是否一致（`li_ppm_derived` 会标出派生值）。

## 边界

- 只收公开数据；组内数据默认不进这个库。
- 摘要级数字可能与原文表格不一致。
- 不同论文的消解方式、全岩 vs 黏土组分不可直接比较。
- 这不是资源量估算，也不做地质解释。
