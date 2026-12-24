---
title: lims-lite
tagline: "本地样品台账：编号、状态与记录的轻量方案。"
repo: https://github.com/beici-dev/lims-lite
status: active
language: Python
topics: [lab, samples, ledger]
order: 9
tests: 8
---

## 它解决什么问题

实验室样品台账常常散在 Excel 和聊天记录里。lims-lite 是一个本地、轻量的样品台账：编号、状态与记录。

## 命令

```bash
./lims init lab.db

./lims sample lab.db --id S-001 --kind clay --lat 0.0 --lon 0.0 --region EXAMPLE
./lims batch lab.db --instrument ICP-MS --standard "NIST 610" --operator me
./lims measure lab.db --sample S-001 --batch 1 --analyte Li --value 42 --unit ppm
./lims measure lab.db --sample S-001 --batch 1 --analyte Li --value 42.3 --unit ppm --qc crm
./lims custody lab.db --sample S-001 --action registered --actor me

./lims show lab.db --sample S-001
./lims qc lab.db
./lims export lab.db --out measurements.csv
```

坐标存在单独的 `sample_location` 表里，导出默认不含；只有显式 `--include-location` 才会带出。8 个测试（全部通过 CLI 子进程）覆盖登记、导出、QC、链式保管与一条端到端流程。

## 应用场景

- 个人或小组的样品编号与测试状态跟踪。
- 离线环境（没有实验室服务器）时先记账。
- 作为后续 LIMS 的数据源头。

## 边界

- 本地工具，不是多用户实验室 LIMS。
- 不含权限、审计日志或仪器接口。
