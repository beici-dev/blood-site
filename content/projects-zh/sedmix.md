---
title: sedmix
tagline: "沉积物来源混合反演。"
repo: https://github.com/beici-dev/sedmix
status: active
language: Python
topics: [sedimentology, mixing, source]
order: 8
tests: 15
---

## 它解决什么问题

沉积物是多个来源端元的混合。sedmix 做来源混合反演：给定端元与样品组成，估计各来源的贡献，并保留约束。

## 接口

```python
from sedmix import EndMember, solve, uncertainty

sources = [
    EndMember("river",  {"Li": 30.0, "d7Li": 5.0, "Cd": 0.10, "d114Cd": 0.2}),
    EndMember("dust",   {"Li": 60.0, "d7Li": 0.0, "Cd": 0.20, "d114Cd": -0.1}),
    EndMember("marine", {"Li": 10.0, "d7Li": 15.0, "Cd": 0.05, "d114Cd": 0.5}),
]
sample = {"Li": 32.0, "d7Li": 5.8, "Cd": 0.11, "d114Cd": 0.25}

fit = solve(sample, sources)          # fit.weights, fit.rms
print(fit.weights)
print(uncertainty(sample, sources, {"Li": 1.0, "d7Li": 0.2, "Cd": 0.01, "d114Cd": 0.02}, n=200, seed=0))
```

## 混合方程

质量分数 `w` 满足 `Σw = 1`、`w ≥ 0`。元素按质量守恒线性混合：

```
Σ_j w_j C_j = C_sample
```

同位素 δ 值以 `w_j C_j` 为权重：

```
δ_mix = Σ_j w_j C_j δ_j / Σ_j w_j C_j
```

对给定 `δ_sample` 这仍是线性的，所以在单纯形约束下做精确最小二乘即可；`linear=True` 可退回常见的 `δ_mix = Σ w_j δ_j` 近似做对照。求解用有效集枚举，15 个测试覆盖权重回收、单纯形约束、锥外样品与蒙特卡洛可复现性。

## 应用场景

- 物源分析：河流、风尘、海洋沉积物的端元贡献。
- 示踪矿物或元素组合的来源。
- 校验端元选择对结果的影响。

## 边界

- 结果依赖端元是否合理；端元错了，反演只是数学上好看。
- 不是年代学，也不直接给搬运路径。
