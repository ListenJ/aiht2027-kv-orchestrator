# AIHT 2027 · Track 3.1 · KV Orchestrator

**基于 SGLang KV Orchestrator 的会话感知 KV Cache 编排**

[![CI](https://github.com/ListenJ/aiht2027-kv-orchestrator/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/ListenJ/aiht2027-kv-orchestrator/actions/workflows/ci.yml)
[![Docs](https://github.com/ListenJ/aiht2027-kv-orchestrator/actions/workflows/docs.yml/badge.svg?branch=main)](https://listenj.github.io/aiht2027-kv-orchestrator/)
[![Release](https://github.com/ListenJ/aiht2027-kv-orchestrator/actions/workflows/release.yml/badge.svg)](https://github.com/ListenJ/aiht2027-kv-orchestrator/releases)
[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)

> **当前状态：报名审核中，目标实现暂停。**
> 2026-12-24 02:50:43 已提交个人报名；主选 **3.1（审核中）**，备选 **5.2（未送审）**。
> 按用户要求，**公开赛审核完成前不开始目标实现**——当前只维护仓库、调研文档、CI/CD 与状态记录。

**仓库**：<https://github.com/ListenJ/aiht2027-kv-orchestrator>  
**文档站**：<https://listenj.github.io/aiht2027-kv-orchestrator/>  
**赛事官网**：<https://modelscope.cn/active/AIHT2027>

## 报名与审核

| 项 | 状态 |
|---|---|
| 报名方式 | 个人报名（1 人） |
| 主选 | 3.1 基于 SGLang KV Orchestrator 的会话感知 KV Cache 编排 — **审核中** |
| 备选 | 5.2 高速高精度桌面与浏览器混合执行引擎 — **未送审** |
| 报名时间 | 2026-12-24 02:50:43 |
| 下一步 | 等待初筛结果（预计 2027-01 中下旬）；通过后再与 Mentor 开题 |

详见 [报名状态](docs/team/registration-status.md)。

## 3.1 要做什么

多轮 Agent 会话反复带着长历史回来。L1 显存放不下时，KV 要换出到 L3，下一轮再读回；
调度和预取的时机直接决定续轮 TTFT、L3 读取量与吞吐。

**目标（审核通过后）**：在 `sgl-router` 与 `sgl-kv-orchestrator` 上，基于 **HiCache Linker Mode**，
根据决策时可见的会话信号（Session、轮次间隔、前缀复用、缓存压力），为每段 KV 选择：
保留在 L1 / 换出到 L3 / 下一轮前预取到 L1。

**基线与验收**：同一 AgentX Weka 轨迹、同一模型 / 缓存配额 / 负载；
主基线为“Linker Mode 开启、会话编排关闭”；
指标为 **续轮 TTFT、请求关键路径上的 L3 读取量、整体吞吐**。
最终交付 **SGLang fork、策略配置、可复现对照报告**（Apache-2.0）。

> 目前没有实现策略，也没有创建 SGLang fork。技术预案与约束见
> [architecture.md](docs/project/architecture.md)。

## 先看这些文档

- [赛事总览](docs/competition/overview.md) — 资格、时间线、评审、奖励
- [26 道公开课题速览](docs/competition/tracks.md) — 每道题的目标、门槛与验收信号
- [提交通道与清单](docs/competition/submission.md) — 报名、最终提交、魔搭双平台接入
- [资源地图](docs/competition/resources.md) — 官方算力 / Token、平台免费额度、上游仓库
- [ADR-0001：主选 3.1，备选 5.2](docs/adr/0001-track-3.1.md)
- [3.1 报名提案与题目理解](docs/project/proposal-3.1.md)
- [技术预案](docs/project/architecture.md) · [路线图](docs/project/roadmap.md) · [团队角色](docs/team/roles.md)
- [基础设施状态](docs/project/infrastructure-status.md)

## 快速开始

要求 Python 3.11+；当前只有一个说明状态的占位 CLI，没有算法实现。

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    Linux/macOS: source .venv/bin/activate
python -m pip install -e ".[dev,docs]"

pytest
ruff check .
mypy src
mkdocs build --strict

kvorch status
```

## 仓库结构

```text
src/aiht2027_kv_orchestrator/   占位包 + `kvorch status`（明确标记未实现）
tests/                          最小占位测试（版本 / 状态）
docs/competition/               赛事调研：26 题、提交通道、资源、来源
docs/project/                   3.1 提案理解、技术预案、路线图、基础设施状态
docs/adr/                       课题决策：主选 3.1 / 备选 5.2
docs/team/                      报名状态、个人分工
.github/workflows/              CI / Docs / Release / ModelScope Sync
```

## CI/CD

| Workflow | 触发 | 做什么 |
|---|---|---|
| `CI` | push main、PR、手动 | ruff、mypy、pytest（Ubuntu / Windows × Python 3.11–3.13）、build、mkdocs strict |
| `Docs` | main 文档相关路径 | `mkdocs build --strict` 并部署 GitHub Pages |
| `Release` | 推送 `v*.*.*` tag | 测试 + 构建 + `twine check` + 创建 GitHub Release |
| `ModelScope Sync` | push main、手动 | 镜像到魔搭模型仓库；**当前仓库未创建且无 secret，会优雅跳过** |
| Dependabot | 每周 | pip 与 GitHub Actions 更新 |

分支保护要求 `lint / type / docs` 与 `build sdist + wheel` 通过；Actions 默认只读权限。

**魔搭镜像待人工处理**：现有魔搭令牌只读，无法创建仓库；目标
`dandelion154/aiht2027-kv-orchestrator` 尚未创建。步骤见
[基础设施状态](docs/project/infrastructure-status.md)。

## 许可

本仓库新增代码：**Apache-2.0**。上游 SGLang / sgl-router / sgl-kv-orchestrator 遵循各自许可。
