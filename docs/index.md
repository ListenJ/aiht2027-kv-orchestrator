# AIHT 2027 · Track 3.1 · KV Orchestrator

**基于 SGLang KV Orchestrator 的会话感知 KV Cache 编排**

> **状态：个人报名已提交，主选 3.1 审核中，备选 5.2 未送审。**
> 按用户要求，**审核完成前不开始目标实现**；当前只维护仓库、调研文档、CI/CD、状态记录。
>
> 报名：2026-12-24 02:50:43 · 个人报名（1 人）

- GitHub：<https://github.com/ListenJ/aiht2027-kv-orchestrator>
- 文档站：<https://listenj.github.io/aiht2027-kv-orchestrator/>
- 魔搭镜像仓库：**待创建**（现有令牌只读；见 [基础设施状态](project/infrastructure-status.md)）

## 先看这三页

1. [报名状态](team/registration-status.md)：主选 3.1 审核中 / 备选 5.2 未送审
2. [3.1 报名提案与题目理解](project/proposal-3.1.md)：提案截图摘要 + 技术理解
3. [赛事总览](competition/overview.md)：赛制、组队、时间线、评审、奖励

## 我们怎么打 3.1

- [ADR-0001：主选 3.1 / 备选 5.2](adr/0001-track-3.1.md)
- [技术预案（未实现）](project/architecture.md)
- [路线图：审核通过后再开工](project/roadmap.md)
- [团队与分工（个人报名）](team/roles.md)
- [26 道公开课题速览](competition/tracks.md)
- [提交通道与清单](competition/submission.md)
- [资源地图](competition/resources.md)
- [来源与核验记录](competition/sources.md)

## 3.1 要做什么

在 `sgl-router` 与 `sgl-kv-orchestrator` 上，基于 **HiCache Linker Mode**，用决策时可见的
会话信号（Session、轮次间隔、前缀复用、缓存压力）为每段 KV 选择：保留在 L1 / 换出到 L3 /
下一轮前预取回 L1。

**验收**：同 AgentX Weka 轨迹、同模型 / 缓存配额 / 负载；基线为 Linker Mode 开、会话编排关；
比较 **续轮 TTFT、请求关键路径上的 L3 读取量、整体吞吐**。交付 SGLang fork、策略配置、
可复现的对照实验报告（Apache-2.0）。

## 仓库工具链

| 能力 | 入口 |
|---|---|
| 每次 push / PR：lint + type + test + build + docs | GitHub Actions `CI` |
| 文档站自动部署 | GitHub Actions `Docs` → GitHub Pages |
| tag 触发 GitHub Release 与产物 | GitHub Actions `Release` |
| main 自动镜像至魔搭模型仓库 | GitHub Actions `ModelScope Sync`（当前未配置 secret，会跳过） |
| 依赖更新 | Dependabot |

## 本地快速开始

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

`kvorch status` 只会输出“审核中 / 未实现”，目前没有算法代码。

## 许可

新增代码采用 **Apache-2.0**。上游 SGLang / sgl-router / sgl-kv-orchestrator 遵循各自许可。
