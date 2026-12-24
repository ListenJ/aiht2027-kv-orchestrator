# 技术架构（3.2 初始方案）

> 这是 bootstrap 阶段的技术设计，**不是已经实现的功能清单**。当前 v0.1 已实现 trace schema / 校验 /
> 统计与 CLI；回放器、仿真器、真实 server 校准在路线图后续阶段交付。

## 1. 目标与非目标

**目标**：给出一个纯 CPU、可复现、可与真实 SGLang 对账的 Agentic KV Cache 研究工具：

1. 统一、版本化的 Agentic trace 格式（以 SGLang `agentic-trace` 为基，扩展时间 / 会话字段）；
2. 闭环回放器：上一轮返回后再发下一轮，保证回放端与 server 端 token 历史一致；
3. 离线 KV 仿真器：至少 LRU / SLRU / TLRU / Priority，page 对齐、共享前缀、逐出时机都可配置；
4. 误差评估：对“策略 × 容量”逐组合计算命中率误差，输出可复核的报告。

**非目标（bootstrap 阶段）**：不试图在 v0.1 就复现 SGLang 的全部 radix cache 语义；不承诺没有真实
server 校准的数字。仿真精度是工程问题，必须由对账实验证明。

## 2. 数据流

```text
AgentX Weka 原始轨迹
        │  （记录来源 / 许可 / 脱敏）
        ▼
Trace Normalizer ──► Trace v0.1（sessions / turns / token ids / arrival / tool gap）
        │                         │
        │                         ├──► 统计与校验（kvsim validate / stats）
        │                         │
        │                         ▼
        │                   Replay Scheduler（虚拟时钟 / 会话依赖）
        │                         │
        │                         ▼
        │                   KV Simulator（page / prefix / policy）
        │                         │
        │                         ▼
        │                   hit rate / eviction trace
        │                         │
        └──────────────►  真实 SGLang server 校准  ◄── same trace
                                  │
                                  ▼
                         误差表 / 报告
```

## 3. Trace 模型（v0.1）

顶层是 JSON 对象：

```json
{
  "metadata": {
    "schema_version": "0.1",
    "source": "agentx-weka",
    "model": "optional-model-id",
    "created_at": "2027-01-31T00:00:00Z",
    "license": "follows upsteam"
  },
  "conversations": [
    {
      "session_id": "session-0001",
      "turns": [
        {
          "index": 0,
          "arrival_time_ms": 0.0,
          "tool_call_gap_ms": 0.0,
          "prompt_token_ids": [1, 2, 3],
          "output_token_ids": [4, 5],
          "messages": [{"role": "user", "content": "..."}]
        }
      ]
    }
  ]
}
```

设计约定：

- `arrival_time_ms` 是请求到达回放器的时间；同一会话内必须非递减；
- `tool_call_gap_ms` 记录上一轮结束到本轮到达之间由工具 / 环境造成的空闲（可显式给出，也可由时间戳推导）；
- `prompt_token_ids` / `output_token_ids` 是校准用 token 序列；`messages` 用于与 benchmark 对齐及人工检查；
- 格式演化通过 `metadata.schema_version` 管理；破坏性变更必须升 minor 并加迁移测试。

> 注：v0.1 使用嵌套 `conversations → sessions → turns` 的显式会话结构，便于表达 session id 与轮次依赖。
> SGLang 当前 `agentic_trace.py` 的输入是 `conversations: [[{messages, prompt_tokens}, ...], ...]`；
> 后续会提供 `to_sglang()` 导出适配，并与 Mentor 确认官方扩展字段的最终形状。

## 4. 模块边界

| 模块 | 职责 | v0.1 状态 |
|---|---|---|
| `agentic_kvsim.trace` | dataclass、校验、加载、JSON 化 | 已实现 |
| `agentic_kvsim.stats` | 会话 / 轮次 / token / gap 统计 | 已实现 |
| `agentic_kvsim.cli` | `validate` / `stats` / `version` | 已实现 |
| `agentic_kvsim.replay` | 虚拟时钟、会话依赖、闭环请求调度 | 计划中 |
| `agentic_kvsim.cache` | page / prefix cache、LRU 及后续策略 | 计划中（LRU 优先） |
| `agentic_kvsim.calibrate` | server 指标读取、逐组合误差表 | 计划中 |
| `agentic_kvsim.export` | SGLang `agentic-trace` / 运行日志导出 | 计划中 |

设计原则：纯 CPU、stdlib 优先；核心数据结构不依赖 GPU；策略以可插拔接口隔离；模块边界可单元测试。

## 5. 命中率的定义（待与 Mentor 确认）

计划同时报告三种口径，最终以官方与 `sglang:cache_hit_rate` 的对齐为准：

1. 全 prompt token 的缓存复用比例：`reused_prompt_tokens / prompt_tokens`；
2. 按请求平均的命中率；
3. 按请求轮次加权的命中率。

验收指标是在“策略 × 容量”组合上，对仿真与真实 server 的命中率之差的绝对值取平均。
**必须逐组合检查最大值**，不能只看均值。误差报告同时保留原始计数，避免聚合掩盖偏差。

## 6. 测试策略

- 单元测试：trace 校验（缺字段 / 非法时间 / 重复 session）、统计、CLI 退出码；
- 属性测试：同一 session 的到达时间非递减、输出不改变输入；
- 金标测试：真实 server 录制的请求 / 命中数据 → 仿真输出误差上限（开题后建立）；
- 离线 CI：不依赖 GPU / 网络；GPU 校准用独立的手动 workflow 或脚本，结果作为 artifact 入库；
- 每个 bug 产生一个最小回归 case；公开 / 留出数据分离，不参与调参。

## 7. 上游与许可

- SGLang / HiSim：以 fork 或适配层方式扩展，遵循 Apache-2.0；
- AgentX Weka trace：沿用原许可，新增部分必须脱敏、可再分发；
- 本仓库新增代码 Apache-2.0；不得把未授权论文全文 / 图表或真实隐私写入公开仓库。
