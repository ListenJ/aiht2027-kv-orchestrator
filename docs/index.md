# Agentic KV-Sim

**AIHT 2027 · 课题 3.2**：Agentic 负载的 trace 集、闭环回放器与离线 KV Cache 仿真器。

> 当前阶段：**Bootstrap（2026-12-24）**。仓库与 CI/CD 已搭建；trace v0.1 的校验与统计已实现；
> 回放器、离线仿真器与真实 server 校准在路线图中。

- GitHub：<https://github.com/ListenJ/aiht2027-kvsim>
- 魔搭模型仓库镜像：<https://modelscope.cn/models/dandelion154/aiht2027-kvsim>
- 文档站：<https://listenj.github.io/aiht2027-kvsim/>

## 先读这三页

1. [赛事总览](competition/overview.md)：赛制、组队、时间线、评审、奖励
2. [全部 26 道课题速查](competition/tracks.md)：方向、门槛、验收信号
3. [提交通道与清单](competition/submission.md)：报名表单字段、最终提交、魔搭接入

## 我们怎么选、怎么打

- [ADR-0001：选 3.2（备选 3.5）](adr/0001-track-3.2.md)
- [3.2 初步提案（报名表草稿）](project/proposal-3.2.md)
- [技术架构](project/architecture.md)
- [路线图](project/roadmap.md)
- [团队分工](team/roles.md)
- [资源地图](competition/resources.md)
- [来源与核验记录](competition/sources.md)

## 仓库工具链

| 能力 | 入口 |
|---|---|
| 每次 push / PR：lint + type + test + build + docs | GitHub Actions `CI` |
| 文档站自动部署 | GitHub Actions `Docs` → GitHub Pages |
| tag 触发 GitHub Release 与产物 | GitHub Actions `Release` |
| main 自动镜像至魔搭模型仓库 | GitHub Actions `ModelScope Sync` |
| 依赖更新 | Dependabot |

## 本地快速开始

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    Linux/macOS: source .venv/bin/activate
python -m pip install -e ".[dev,docs]"
pytest
ruff check .
mypy src
mkdocs serve
```

```bash
kvsim validate examples/mini_trace.json
kvsim stats examples/mini_trace.json
```

## 许可

新增代码采用 **Apache-2.0**。AgentX Weka 轨迹与上游 SGLang / HiSim 遵循各自许可。
