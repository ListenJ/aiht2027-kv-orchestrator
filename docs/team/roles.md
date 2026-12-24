# 团队分工（1–3 人可裁剪）

> 3.2 建议 2–3 人。没有“只写代码”或“只写文档”的角色：每个人都要有可复现的实验记录与贡献说明。
> 以下为 bootstrap 建议，等成员确定后按实际背景调整。

## 角色矩阵

| 角色 | 主要责任 | 关键交付 | 可并行工作 |
|---|---|---|---|
| **Lead / Trace & Data** | 课题对接、申报与进度；trace schema、数据来源 / 许可 / 脱敏；数据集合规与发布 | trace schema v0.1、来源与许可清单、魔搭数据集 Card、最终提案 / 报告 | 数据清洗、统计、与 Mentor 对齐字段 |
| **Replay & Calibration** | 闭环回放器；真实 SGLang server 的配置、指标采集与对账；误差报告 | 回放器、server 校准脚本、逐组合误差表、原始日志 | server 环境、运行脚本、指标定义 |
| **Cache Simulation** | 缓存模型：page / prefix / 逐出；LRU → SLRU / TLRU / Priority；测试与 CLI | 仿真器、单元测试、金标回归、误差归因 | 模拟器策略、边界条件、性能 / 内存 |

1 人队：按 Trace → Replay → Sim 顺序推进；先保证阶段任务，再扩策略。
2 人队：一人 Data + Replay，一人 Cache + Calibration；Lead 由其中一人兼任。
3 人队：各主一摊，但每周互相 review。

## RACI（简化）

| 事项 | Lead / Data | Replay / Calib | Cache |
|---|---|---|---|
| 报名、Mentor 沟通 | A/R | C | C |
| Trace schema / 数据集 | A/R | C | C |
| 回放器 | C | A/R | C |
| 真实 server 对账 | C | A/R | C |
| 仿真器 / 策略 | C | C | A/R |
| CI/CD / 文档站 | A/R | C | C |
| 最终报告 / 答辩 | A/R | R | R |

## 协作约定

- **唯一事实来源**：GitHub `main` + GitHub Issues / PR；聊天记录不能替代 issue / 文档。
- Issue 模板：背景 / 预期结果 / 验收方式 / 依赖；PR 必须关联 issue 并通过 CI。
- 分支：`feat/<topic>`、`fix/<topic>`、`exp/<topic>`；实验在 `exp/` 下注明预算与日期。
- 提交前缀：`feat` / `fix` / `docs` / `infra` / `exp` / `data` / `chore`。
- 每周一次 30 分钟同步：上周结果 → 本周假设 → 需要 Mentor 回答的问题 → 风险。
- 所有实验必须记录：代码版本、配置、环境、seed、原始输出位置；失败结果保留。
- 数据与模型权重不入普通 Git 历史；用魔搭 Hub + 记录 revision / URL。
- 任何 token、Cookie、个人隐私信息不得入库。

## 每周同步模板（Issue / 文档）

```text
## 上周
- 做了什么 / 与哪条验收指标相关
- 结果（带链接）

## 本周
- 假设 / 计划 / 预期指标

## Mentor 问题
- ...

## 风险
- ...
```
