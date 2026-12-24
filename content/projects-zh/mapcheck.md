---
title: mapcheck
tagline: "空间预测的诚实评估：先拿走地面，再看分数。"
repo: https://github.com/beici-dev/mapcheck
status: active
language: Python
topics: [spatial-cv, evaluation, geostatistics]
featured: true
order: 3
tests: 14
---

## 它解决什么问题

空间数据几乎总有空间自相关，正例又少。随机交叉验证会把“记得地图”当成“预测能力”，AUC 被夸大。mapcheck 提供空间分块 CV、缓冲带、随机对照，以及一次性的审计报告。

## 使用

```python
from mapcheck import LogisticRegression, audit, lift, calibration

report = audit(lambda: LogisticRegression(), X, y, lat, lon, block_km=110)
print(report)
# {'random_auc': ..., 'blocked_auc': ..., 'inflation': ...,
#  'block_km': 110.0, 'n_scored': ..., 'n_total': ..., 'positives': ...}

print(lift(y, oof_proba, fractions=(0.1,)))
print(calibration(y, oof_proba, n_bins=10))
```

任何有 `fit(X, y)` 与 `predict_proba(X)` 的对象都可以替换内置模型。

## 应用场景

- 化探异常与成矿远景图：报告随机 CV 与空间 CV 的差值，而不是只报最好看的 AUC。
- 遥感分类 / 土地覆盖：测试点离训练点太近时，先缓冲。
- 任何“位置就是特征”的预测：比较 `block_km` 的敏感性。
- 论文审稿：用 `n_scored` 与 `n_total` 检查分母是否被藏掉。

## 边界

- 不建模、不画图、不做地质解释。
- 除 numpy 外零依赖。
- 正例极少时结果本身也会不稳定；它把分母摊开，而不是给一个确定答案。
