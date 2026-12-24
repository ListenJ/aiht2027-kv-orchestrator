# Agentic KV-Sim

[![CI](https://github.com/ListenJ/aiht2027-kvsim/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/ListenJ/aiht2027-kvsim/actions/workflows/ci.yml)
[![Docs](https://github.com/ListenJ/aiht2027-kvsim/actions/workflows/docs.yml/badge.svg?branch=main)](https://listenj.github.io/aiht2027-kvsim/)
[![Release](https://github.com/ListenJ/aiht2027-kvsim/actions/workflows/release.yml/badge.svg)](https://github.com/ListenJ/aiht2027-kvsim/releases)
[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Open in ModelScope](https://img.shields.io/badge/ModelScope-aiht2027--kvsim-624aff?logo=modelscope&logoColor=white)](https://modelscope.cn/models/dandelion154/aiht2027-kvsim)

> **魔搭 AI 公开赛 2027 · 课题 3.2** — Agentic 负载的 trace 集、闭环回放器与离线 KV Cache 仿真器。
> 状态：**Bootstrap（2026-12-24）**。仓库 / CI/CD / trace v0.1 已落地；回放器、仿真器与真实 server 校准在路线图中。

**文档站**：<https://listenj.github.io/aiht2027-kvsim/> ·
**魔搭镜像**：<https://modelscope.cn/models/dandelion154/aiht2027-kvsim> ·
**赛事官网**：<https://modelscope.cn/active/AIHT2027>

## 我们在做什么

Agentic 多轮负载的 KV Cache 命中率，决定了续轮 TTFT、L3 读取量和推理成本。这个课题要做的是：

1. 把公开的 **AgentX Weka** 轨迹整理成统一、可复现的 trace 格式；
2. 做**闭环回放器**（上一轮返回后才发下一轮，回放端与 server 端看到相同 token）；
3. 做**纯 CPU 离线仿真器**（至少 lru / slru / tlru / priority），在“策略 × 容量”网格上与
   真实 SGLang server 的命中率对齐（及格：平均 ≤2pp、单组合 ≤5pp；优秀：平均 ≤1pp）。

目标交付：可 `pip install` 的独立包、trace 数据集、回放器、仿真器、误差报告、测试与复现脚本；
同步开源到 GitHub 与魔搭社区。详见 [3.2 初步提案](docs/project/proposal-3.2.md)。

## 先看这些文档

- [赛事总览](docs/competition/overview.md) — 资格、组队、时间线、评审、奖励
- [26 道公开课题速览](docs/competition/tracks.md) — 每道题的目标、门槛与验收信号
- [提交通道与清单](docs/competition/submission.md) — 报名表字段、最终提交、魔搭全栈接入
- [资源地图](docs/competition/resources.md) — 官方算力 / Token、平台免费额度、上游仓库
- [选型 ADR](docs/adr/0001-track-3.2.md) — 为什么主选 3.2、备选 3.5
- [技术架构](docs/project/architecture.md)、[路线图](docs/project/roadmap.md)

## 快速开始

要求 Python 3.11+，运行期无第三方依赖。

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
python -m pip install -e ".[dev,docs]"

pytest
ruff check .
ruff format --check .
mypy src
mkdocs build --strict

kvsim validate examples/mini_trace.json
kvsim stats examples/mini_trace.json
```

也可以直接 `python -m agentic_kvsim validate examples/mini_trace.json`。

## 仓库结构

```text
src/agentic_kvsim/     trace v0.1 校验 / 统计 / CLI（运行期零依赖）
tests/                 单元测试 + 合成 mini trace
examples/              示例输入
docs/competition/      赛事调研：26 题、提交通道、资源、来源
docs/project/          3.2 提案、架构、路线图
docs/adr/              选题决策记录
docs/team/             分工与报名模板（不含真实个人数据）
.github/workflows/     CI / Docs / Release / ModelScope Sync
```

## CI/CD 一览

| Workflow | 触发 | 做什么 |
|---|---|---|
| `CI` | push main、PR、手动 | ruff、mypy、pytest（Ubuntu / Windows × Python 3.11–3.13）、构建 sdist/wheel、mkdocs strict |
| `Docs` | main 改动 docs / mkdocs.yml | `mkdocs build --strict` 并部署到 GitHub Pages |
| `Release` | 推送 `v*.*.*` tag | 测试 + 构建 + `twine check` + 创建 GitHub Release 并附产物 |
| `ModelScope Sync` | push main、手动 | 把 main 镜像到魔搭模型仓库；未配置 `MODELSCOPE_TOKEN` secret 时优雅跳过（不失败） |
| Dependabot | 每周 | pip 与 GitHub Actions 依赖更新 PR |

## 数据与许可

- 本仓库新增代码：**Apache-2.0**（见 [LICENSE](LICENSE)）。
- AgentX Weka trace：沿用原许可，新增部分必须脱敏、可再分发。
- SGLang / HiSim 等上游：遵循各自许可；本仓库不复制未授权的论文、图表或个人数据。
