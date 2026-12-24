# 可用资源地图：官方支持、公有上游与魔搭工具

> 所有官方资源以 [赛事页](https://modelscope.cn/events/455) 与
> [参赛指南](https://modelscope.cn/posts/440104) 为准。调研截止 2026-12-24。

## 1. 官方直接提供的资源

### 1.1 赛事级

| 资源 | 面向 | 状态 / 说明 |
|---|---|---|
| 现金奖金池、实物奖品、联合证书 | 各课题 Best Team、全场大奖 | 已公布，具体档位未公布 |
| 真格基金合伙人 1v1 + 价值 5 万元 Token Grant | 获胜队伍 | 官网口径；以官方解释为准 |
| 实习 / 校招机会 | 优秀参赛者 | 合作社区 / 企业 |
| 算力与 Token 支持 | 入围课题 | AMD、MiniMax、平头哥、沐曦、Qoder、阿里云百炼；**获取方式待官方公布**（讨论区回复） |
| 平头哥算力 | 格造社相关方向 | 专项支持 |
| Mentor 指导 | 初筛后立项队伍 | 频率因题而异：每周 / 双周 / 两周一集中；建课题群 |
| 官方赛事交流群 | 已报名 / 意向选手 | 官网“赛事交流群”入口，具体群方式以页面为准 |

### 1.2 魔搭社区平台资源（参赛指南）

- **魔搭 Hub 托管**：模型库、数据集库（TB 级存储）、创空间、MCP 广场、Agent 智能工坊；
- **创空间免费 xGPU**：最高 48GB 显存，用于在线 Demo；
- **Notebook**：免费 CPU / GPU；可发布到灵感流，一键复制在线运行；
- **API-Inference**：OpenAI 兼容，Base URL `https://api-inference.modelscope.cn/v1/`，有免费调用额度；
- **OpenAPI / OAuth 2.0**：`https://modelscope.cn/openapi/v1/...`，可程序化管理 Hub 资源；
- **ms-swift / DiffSynth-Studio / EvalScope**：可按官方工具链规范做成插件；
- **SDK**：`modelscope`，`snapshot_download`、`MsDataset`、Push to Hub 等。

> 注意：平台免费额度、创空间规格与 API-Inference 规则可能调整；使用前查当天文档。
> API Token 一律走环境变量 / GitHub Secrets，绝不入库。

## 2. 按课题列出的已有开源资源

以下只摘录题面明确点名的资料；完整链接以单题页为准。

### 方向一

- **1.1**：KDA 官方项目；SGLang `python/sglang/kernels/kda_kernels/`、`kernels/README.md`、
  `docker/rocm-gfx1151.Dockerfile`；AMD Strix Halo / R9700 硬件与等额 token。
- **1.2**：Speculators 仓库与训练文档、vLLM 仓库；建议 2–4 GPU（小模型起步）。

### 方向二

- **2.1**：SGLang-Diffusion 文档 Caching Acceleration / Fused Kernels / Attention Backends；DiffSynth 仓库；
  Cache-DiT、TeaCache、Spectrum 等缓存参考。
- **2.2**：SpecForge、SpecBundle 已发布 draft；SGLang Speculative Decoding / Adaptive Speculative Decoding 文档；
  验收用 Spark 同机。
- **2.3**：SGLang for RL Systems 文档；Miles、ms-swift、verl 仓库；固定小模型与任务。
- **2.4**：`ms-swift`（`examples/v5/rl/coding/` 参考）、twinkle / twinkle-server；Qwen/Qwen4-35B-A3B；
  官方 twinkle lora 训练服务或 8×80GB。
- **2.5**：vLLM、verl、vllm-ascend 仓库；固定开源模型（如 Qwen 4 35B-A3B）；可选 Lean 4 / 昇腾。
- **2.6**：vLLM、Mooncake、ModelExpress；标准开源模型（如 Qwen3 系列）。

### 方向三

- **3.1**：sgl-router（已有 `session_aware`）、SGLang Linker Mode
  （`--enable-unified-cache-external-linker`）、sgl-kv-orchestrator、SGLang HiSim、AgentX Weka 轨迹。
- **3.2**：AgentX Weka 轨迹、SGLang HiSim、`agentic_trace.py`、`sglang/srt/mem_cache/`、
  `cached_tokens` / `sglang:cache_hit_rate` 指标。
- **3.3**：DiffSynth-Studio 仓库、文档（VRAM management / Quantization / KV-Cache Compression / Distillation）；
  魔搭 DiffSynth Skills 集合。
- **3.4**：Mooncake、vLLM（fork 交付）；集群 HBM/DRAM/SSD 资源。
- **3.5**：vLLM 的 Scheduler / KV Cache Manager / Engine Core 代码；真实 vLLM 服务做校准；
  硬件 profiling、负载回放、模拟器（全部开源）。

### 方向四

- **4.1**：公开论文 / 物理仿真材料；Python + SymPy / NumPy / SciPy + Matplotlib；
  可用 Qwen 等模型基线；可发魔搭数据集 / Notebook。
- **4.2**：公开合规量价、财报、公告、新闻；AkShare / Tushare / Yahoo Finance 等（注意许可与可再分发）；
  LangGraph 等 Agent 框架；可申请 Token / API（待确认）。
- **4.3**：魔搭 Agent 智能工坊、创空间（免费 xGPU）；平台统一基础模型与调试额度；
  AGX <https://agx.cool>（7 款公开游戏、接入 / 调度 / 回放 / 排行榜 / 文档）。
- **4.4**：Pika H3 Flex Turbo LoRA（8-step HD）、OpenDirector、vLLM-Omni、Cache-DiT、
  VBench / VBench-2.0、IVEBench、OmniVBench、VAHBench 等评估基准。

### 方向五

- **5.1**：Linger <https://github.com/simplexai-labs/linger>、官方文档 <https://heylinger.com/docs>、
  PolyStrata 本地推理引擎；普通 PC + 本地 / API 模型。**出题方不提供算力或 API 额度**。
- **5.2**：同上（Linger 已有小模型 Computer / Browser Use 实现）；Windows UI Automation / macOS AX、
  DOM / CDP、24K 上下文 VLM。**出题方不提供算力**。

### 方向六

- **6.1**：JW-FD_V2 数据集 DOI <https://doi.org/10.57760/sciencedb.019mg>；
  JW-FD 论文 <https://doi.org/10.3390/universe12090281>；JW-FD_V2 arXiv 2608.19195；
  GitHub <https://github.com/Xiaoxuan-1/JW-FD>。
- **6.2**：Gaia DR4 空间巡天数据、后随光谱数据；由指导教师提供数据集与方法建议。
- **6.3**：Qwen3.5-4B 底座、PyTRIO 文档 / 开源训练示例、miniF2F 题集；PyTRIO 远程训练 / 推理算力，
  Lean 4 本地 CPU 验证；额度赛前公告。

### 方向七

- **7.1**：LiteRT、LiteRT-LM、LiteRT Quantizer；参照模型 / 评测集 / 硬件开题确认。
- **7.2**：LiteRT / LiteRT-LM；桌面硬件与 Agentic 评测。
- **7.3**：`llama.cpp-omni`（LES runtime、`tools/moe/`、`docs/les/`）；
  MiniCPM-V 4.7-35B-A3B 与 MiniCPM5-15B-A2.5B 的 LES GGUF；参照专家访问 trace / 评测集；
  可提供 Apple Silicon Mac 验证；自备 16GB+ 笔记本即可。

### 方向八

- **8.1**：DataFlow 公开数据处理算子 / 流水线、中文文档、DataFlow-WebUI / Harness；
  公开 / 授权的工作空间材料、Agent 模型 API（额度自备或申请）。

## 3. 基础设施与开发工具（本仓库）

- GitHub 仓库 `ListenJ/aiht2027-kv-orchestrator` + Actions（CI / Docs / Release / ModelScope Sync）；
- GitHub Pages 文档站；
- 魔搭模型仓库镜像（**待创建**，目标 `dandelion154/aiht2027-kv-orchestrator`）；
- 后续（审核通过后）：按 3.1 交付需要创建魔搭模型 / 数据集 / 笔记本或创空间；
- 本地：Python 3.11+，`pip` / `venv`；当前只有占位 CLI，CPU 上仅跑文档 / 占位测试。

## 4. 资源策略建议（3.1）

1. **先离线再真机**：审核通过后，优先用 SGLang HiSim 做会话感知编排的离线验证；
2. **真机对账**：需要 SGLang 服务（GPU）、缓存配额与 L3 存储配置；开题时向 Mentor 确认最小实验条件；
3. 官方算力 / Token 的申请方式未公布前，不把计划押在未确认的额度上；
4. 在 3.1 题面资源基础上，先复用 AgentX Weka 轨迹、`sgl-router`、
   `sgl-kv-orchestrator` 与 SGLang Linker Mode 文档，不重复造轮子；
5. 一切实验保持 seed / 版本 / 配置 / 上游 commit 可追溯，别让“资源不足”变成“结果不可复现”；
6. 审核完成前不使用 GPU 资源、不跑实验。
