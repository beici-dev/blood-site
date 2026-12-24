---
title: beici-core
tagline: "共享的最小核心：数据模型、单位、溯源、导出与不确定度。"
repo: https://github.com/beici-dev/beici-core
status: toolkit
language: Python
topics: [data-model, units, provenance, uncertainty]
order: 5
tests: 15
---

## 它解决什么问题

多个地学工具各自实现 I/O、单位、错误处理与导出，重复且容易不一致。beici-core 把这些共享层抽出来：`Sample → Measurement → Result` 数据模型、显式单位与量纲转换、溯源对象（仪器、标准物质、校准批次、代码提交哈希）、CSV/JSON/LaTeX 导出，以及不确定度传播。

## 使用

```python
from beici_core import Measurement, Provenance, Sample, unit, to_csv

sample = Sample(id="S-001", kind="marine sediment")
m = Measurement(
    sample=sample,
    analyte="Li",
    quantity=unit("ppm").quantity(42.0),
    provenance=Provenance(instrument="ICP-MS", standard="NIST 610",
                          calibration_batch="2026-12-A", commit="abc1234"),
    uncertainty=1.2,
    lod=0.5,
)
print(m.quantity.to("wt%").value)   # 0.0042
to_csv([m], "out.csv")
```

不确定度传播：

```python
from beici_core import propagate

out = propagate(lambda li: li * 2, {"li": 42.0}, {"li": 1.2}, n=10000, seed=0)
print(out.p50, out.sigma, out.n_dropped)
```

## 应用场景

- 仪器数据入库：单位、检出限、标准物质、校准批次一次记全。
- 论文表格：从同一份 Measurement 导出 CSV / LaTeX，避免手抄。
- Monte Carlo 不确定度：派生值的区间与丢弃样本数一起报告。
- 其他仓库的共享底座。

## 边界

- 它是共享核心，不是完整的实验室信息管理系统。
- 溯源记录的是“谁产生了这个数”，不判断数据是否合理。
