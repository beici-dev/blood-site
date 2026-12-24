---
title: coda-lite
tagline: "成分数据分析的最小实现：闭合、对数比与 Aitchison 距离。"
repo: https://github.com/beici-dev/coda-lite
status: active
language: Python
topics: [compositional-data, geochemistry]
order: 4
tests: 15
---

## 它解决什么问题

地球化学数据几乎都是成分数据：总和固定，只有相对信息。直接对原始比例做统计会引入虚假相关（闭合效应）。coda-lite 提供常用的变换与距离。

## 使用

```python
import numpy as np
from coda import clr, ilr, aitchison_distance, multiplicative_replacement

x = multiplicative_replacement([0.5, 0.0, 0.5], delta=1e-3)
print(clr(x))
print(aitchison_distance(x, [1/3, 1/3, 1/3]))
```

| 函数 | 作用 |
| --- | --- |
| `closure(x)` | 闭合到总和为 1 |
| `clr / clr_inv` | 中心对数比及其逆 |
| `alr / alr_inv` | 加性对数比（指定参考成分） |
| `ilr / ilr_inv` | 等距对数比（Helmert 式划分） |
| `aitchison_distance(x, y)` | Aitchison 距离 |
| `multiplicative_replacement(x, delta)` | 乘法零替换（delta 应来自检出限） |
| `variation_matrix(X)` | 变差矩阵 |

## 应用场景

- 全岩主量/微量元素在建模前做对数比变换。
- XRD 矿物组成、粒度组成等闭合数据。
- 用 Aitchison 距离比较样品，而不是欧氏距离。
- 把检出限以下的零值显式替换，而不是悄悄加一个常数。

## 边界

- 未实现稳健统计（中位数中心、稳健协方差）、零的 EM 估计、基于模型的零处理。
- `ilr` 使用固定 Helmert 式划分；需要别的划分时用 `clr` 手工构造。
- `variation_matrix` 用样本方差（`ddof=1`）。
