---
title: assay
tagline: "一个会拒绝出稿的科研工作流。"
repo: https://github.com/beici-dev/assay
status: active
version: v0.2.1
doi: 10.5281/zenodo.25430549
language: Python
topics: [reproducibility, provenance, audit, geoscience]
featured: true
order: 1
tests: 15
---

## 它解决什么问题

AI 可以快速生成论文和代码，但“看起来对”的数字不是可验证的数字。assay 把四个独立工具编进同一条流程，对论文项目做一次化验：

- 正文里的每个小数是否由结果文件渲染（claimforge）
- claim 的叙述是否与数字一致（sciagent）
- 模型在确定性任务上的表现（geoveribench，无 LLM 裁判）
- 流水线阶段是否齐全（op1-pipeline）

一次运行输出统一的 `assay-verdict.json`：每个阶段的状态、退出码、耗时和输出尾部。跳过阶段必须写明理由。

## 使用

```bash
git clone https://github.com/beici-dev/assay
cd assay

./assay status                 # 本机有哪些组件可用
./assay init ./my-paper        # 新建论文项目骨架
ASSAY_SCIAGENT_DIR=/path/to/sciagent ./assay verify ./my-paper
./assay bench                  # 校验 14 个审计案例
./assay geobench list          # 地学确定性任务
```

| 命令 | 作用 |
| --- | --- |
| `assay init <dir>` | 新建论文项目骨架 |
| `assay status` | 组件可用性 |
| `assay verify [dir]` | 完整化验，写出 verdict |
| `assay bench` | 审计基准：校验或给审计器打分 |
| `assay geobench` | 地学微任务基准 |
| `assay pipeline` | 读取流水线阶段状态 |

退出码：`0` 无失败（PASS / PARTIAL），`1` 有 REJECT，`2` 用法错误。

## 应用场景

- **投稿前自查**：正文数字与 `results/` 是否一一对应，图里的值是否来自同一份结果。
- **审计 AI 生成的草稿**：不信任生成器，只信任可追溯的绑定。
- **CI 闸门**：在论文仓库里跑 `assay verify`，失败就不允许合并或发布。
- **方法教学**：把“分母诚实、跳过有理由、基准无 LLM 裁判”做成可运行的反例集。

## 边界

- 数字闸门证明**出处**，不证明结论为真。
- 基准测的是**该不该拒绝**，不是模型有多聪明。
- assay 是编排层，不包含四个组件的实现；运行时需要它们各自的仓库。

## 图件

<figure>
  <img src="/figures/assay-arch.png" alt="Assay 架构：claimforge、sciagent、geoveribench、op1-pipeline 四个组件编排成一个 verdict">
  <figcaption>四个独立组件保留各自仓库与许可证，Assay 只负责编排与 verdict 协议。</figcaption>
</figure>

<figure>
  <img src="/figures/assay-bench.png" alt="Assay 审计基准的 14 个对抗案例结果">
  <figcaption>审计基准：14 个案例测“该不该拒绝”，误杀案例保留并记为已知问题。</figcaption>
</figure>
