# 全部 26 道公开课题：一页式速查 + 分方向详解

> 信息转录自官网 26 道课题页（调研日 2026-12-24）。
> 点击课题标题可打开官方单题页；资源与验收以官方页面为准。
> 方向编号：1 Infra 系统与异构算力 / 2 Post-training / 3 推理经济性 / 4 递归自我改进（RSI） /
> 5 Personal Agent / 6 AI for Science / 7 端侧 AI（Edge AI） / 8 大模型数据。

## 0. 选型速查表

| # | 课题（简称） | 出题方 / 导师 | 主要依赖 | 算力门槛 | 验收信号 |
|---|---|---|---|---|---|
| 1.1 | 面向 AMD 的多后端 Kernel Design Agent | SGLang · Kevin Mi / Yichi Zhang | Triton/HIP、KDA、AMD GPU | **高**：Strix Halo 为主，R9700 进阶 | 数值一致、算子加速比、端到端收益、token 额度 |
| 1.2 | 投机解码 OPD 的拒绝状态提取 | vLLM Speculators · 赵杉佳雯 | PyTorch、vLLM、Speculators | **高**：建议 2–4 张 GPU | 正确导出拒绝 token 的隐藏状态并完成训练更新 |
| 2.1 | SGLang-Diffusion × DiffSynth 稀疏注意力 | SGLang / DiffSynth · Hanlin Tang | 扩散模型、CUDA/Triton | **高** | 质量约束下端到端加速 |
| 2.2 | Reason / Agentic 负载的投机解码蒸馏与自适应 Serving | SGLang / SpecForge · Kan Wu | PyTorch、EAGLE3、SGLang | **高** | 同机复现接受长度、端到端加速、精度不变 |
| 2.3 | Agentic RL 轻量化训推协同 | SGLang / Miles · Zhichen Zeng | RL、PyTorch、SGLang RL 接口 | **高**：多卡 | 同等效果用时、权重版本可追溯 |
| 2.4 | 基于 Qwen4-35B-A3B 训练网站代码生成模型 | ms-swift · Yuze Zhao | Python、PyTorch、HTML/CSS/JS | **高**：建议 8×80GB 或 twinkle | 留出需求集一次生成；四项评分；可复现 |
| 2.5 | RL 后训练“训推零误差”推理优化与验证 | vLLM · Ao Shen | vLLM、verl、CUDA/Triton | **高** | bitwise 0 mismatch（或严格误差界）+ 吞吐 |
| 2.6 | vLLM 秒级自愈与极速热切换 | vLLM · Ao Shen | vLLM、传输 / 显存 / RDMA | **高** | 全参数 100% 一致、秒级恢复 / 切换、吞吐 |
| 3.1 | SGLang KV Orchestrator 会话感知编排 | SGLang · Zhangheng Huang / Yichi Zhang | Rust + Python、SGLang、HiSim | 中高 | 续轮 TTFT、关键路径 L3 读取量、吞吐 |
| 3.2 | Agentic 负载 trace 集、回放器与离线 KV 仿真器 | SGLang · Zhangheng Huang / Yichi Zhang | Python / Rust、SGLang 缓存代码 | **低：纯 CPU 可开发** | 4 策略 × 多容量的命中率平均误差 ≤2pp（优秀 ≤1pp） |
| 3.3 | Diffusion 模型的计算资源优化 | DiffSynth · 段忠杰 | PyTorch、DiffSynth-Studio | 中高 | 固定硬件下显存 / 内存 / 速度收益 + 报告 |
| 3.4 | 分布式多级 KV cache 池 | Mooncake / vLLM · Teng Ma / Yifan Qiao | Mooncake、vLLM、分布式系统 | **很高**：集群 | HBM/DRAM/SSD 复用、TTFT、成本 |
| 3.5 | 高保真 vLLM Simulator 与推理成本优化 | vLLM · Jiangyun Zhu | vLLM 调度 / KV 管理器、离散事件仿真 | **低：CPU 模拟**，需 GPU 校准 | 行为一致性、预测误差、模拟效率、优化有效性 |
| 4.1 | 工程物理长链推理评测集 + RSI | LlamaFactory · 郑耀威 | 物理建模、Python、SymPy/NumPy/SciPy | 低（真实评测另算） | 24 题 / 8 方向、过程评分、3 轮 RSI、留出测试 |
| 4.2 | 开放世界股票预测与 RSI | LlamaFactory · 郑耀威 | Python、金融数据、Agent 编排 | 低（需 API Token） | 防前视泄露、IC/RankIC、夏普 / 回撤、过程分 |
| 4.3 | Long-Horizon RSI：长程任务自改进 Agent | HKUDS · 黄超 / 吴浩哲 | Python、Agent harness、AGX | 平台托管 / 统一模型 | 通用任务 70% + 游戏 30%；封闭赛季；冻结版 |
| 4.4 | AIGC 视频制作的递归自我改进 | vLLM · 汪志鹏 / 刘红升 / 姚霖 | Flow Matching、视频生成、vLLM-Omni | **很高**：视频模型 | 三层贯通、组合加速、eval 与知识库、跨模型迁移 |
| 5.1 | 低并发事件驱动 Personal Agent / 高频信号 | Simplex AI · 张博 / 邢哲宁 | Python/Go/TS/Rust、事件驱动 | **低**：普通 PC，出题方不给额度 | 多模态源、Token 降 ≥80%、不阻塞、误打扰 |
| 5.2 | 桌面 + 浏览器混合执行引擎 | Simplex AI / Linger · 张博 / 宾俊文 | UIA / A11y / DOM / CDP、VLM | **低**：普通 PC，出题方不给额度 | 15–30 题、通过率 ≥90%、24K 上下文、人工接管 |
| 6.1 | 太阳耀斑因果推理多智能体 | 国家天文台 × 他山 · 林佳本 / 邵明福 | 太阳磁场时序、TSS、多智能体 | 中 | 客观 15% + 专家 85%；TSS、机理、系统能力 |
| 6.2 | Gaia DR4 候选体筛选与后随观测规划 | 国科大 × 他山 · 欧仕刚 / 张健 | Python、统计 / 物理建模、Agent | 中 | 定量评测，机时预算下筛选与排序 |
| 6.3 | 开源小模型学 Lean 4 证明 | PyTRIO × 他山 · 宋志学 / 林泽毅 | Qwen3.5-4B、Lean 4、微调 / RL | 中：PyTRIO 远程算力 | 可验证的证明、训练后模型、训练代码 |
| 7.1 | LiteRT 低比特量化与异构加速 | Google LiteRT · Weiyi Wang / Jingjiang Li | LiteRT、量化、CPU/GPU/NPU | 中高：设备待定 | 低比特混合精度、流式预取、异构算子 |
| 7.2 | LiteRT 多 Agent 并发推理与端云协同 | Google LiteRT · Changming Sun / Shuangfeng Li | LiteRT-LM、连续批处理、KV 复用 | 中高 | 并发吞吐、TTFT、内存、卸载率、任务质量 |
| 7.3 | 端侧 MoE 专家流式推理 | 面壁智能 · 蔡天驰 | C++、Python、llama.cpp-omni、MoE | **低**：16GB+ 笔记本，无需集群 | 输出逐 token 一致、两套 MoE 几何、读取量 / 预取 |
| 8.1 | Agent 长程推理数据开源工具 | PKU DCAI · 张文涛 | Python、Agent、DataFlow | 低 | 可重置任务包、真实轨迹、自动评分、回放复现 |

> “算力门槛”是根据题目声明的参考，不是官方评级。**3.2 / 3.5 是唯二明确以纯 CPU 为核心开发环境的题目**；
> 5.1 / 5.2 / 8.1 对 GPU 也较友好。

---

## 方向一 · Infra 系统与异构算力

### 1.1 OpenKDA

**面向 AMD 的开源多后端 Kernel Design Agent（OpenKDA）** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=1.1) ·
SGLang 社区；Mentor：Kevin Mi、Yichi Zhang（RadixArk MTS，SGLang Maintainer）。

- **目标**：把 KDA（生成→验证→测速→迭代的 Kernel Design Agent）从 CUDA 搬到 AMD，
  固定算子、Strix Halo 为主、R9700 进阶；每队 token 额度相同。
- **任务**：搭出 agent 流程；阶段任务是在一个指定算子上跑通全流程并通过正确性测试。
- **验收**：生成算子与参考实现数值一致；算子级加速比；Strix Halo 上 SGLang 端到端收益；不超 token 额度。
  合入 `kda_kernels` 规范不是硬条件。
- **已有基础**：KDA 官方项目；`sglang/python/sglang/kernels/kda_kernels/` 与 `kernels/README.md`；
  `docker/rocm-gfx1151.Dockerfile`。
- **建议**：2–3 人，**强烈不推荐 1 人**；要求 Triton/HIP、GPU 性能分析、agent 工具。
- **许可**：Apache-2.0。**交付**：独立仓库（agent 流程、算子定义、测试、生成的算子）+ 报告。

### 1.2 拒绝状态提取

**面向投机解码在线蒸馏的拒绝状态提取** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=1.2) ·
vLLM Project Speculators Team；Mentor：赵杉佳雯（Red Hat ML Engineer）。

- **目标**：打通 Speculative Decoding 的 On-Policy Distillation（OPD）数据通路：
  导出目标模型验证时被拒绝 token 的隐藏状态给 draft 训练。
- **任务**：扩展 vLLM 隐藏状态提取接口，导出 token、位置、接受 / 拒绝标记及隐藏状态；
  接入 Speculators，完成生成→验证→状态导出→参数更新的最小闭环。
- **验收**：可复现样本；脚本核对 token / 位置 / mask / hidden states 对齐；
  训练端读取后完成参数更新；报告基线、接受率、延迟、状态导出的额外开销。
- **资源**：建议小模型起步，按 2–4 张 GPU 规划（开题确定）。
- **建议**：2–3 人；PyTorch / Transformer / 投机解码；vLLM 或 GPU 优化经验优先。
- **交付**：独立仓库 + 代码 + 训练示例 + 检查脚本 + 报告；对 vLLM / Speculators 的改动给出版本与补丁。

---

## 方向二 · Post-training

### 2.1 SGLang-Diffusion × DiffSynth

**稀疏注意力与动态缓存 / 蒸馏协同加速引擎** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=2.1) ·
SGLang 社区、魔搭 DiffSynth；Mentor：Hanlin Tang（SGLang Maintainer）。

- **目标**：固定模型下分析注意力的时空稀疏结构，实现 GPU 算子，并与 Cache-DiT / TeaCache / Spectrum
  等已有缓存加速叠加测试。
- **阶段任务**：稀疏结构分析报告（不写算子也可验收）。
- **验收**：质量不低于约定线的前提下比较端到端加速比；同机可复现。可作 attention backend 提 PR。
- **资源**：SGLang-Diffusion 的 Caching Acceleration、Fused Kernels、Attention Backends 文档；DiffSynth 仓库。
- **建议**：2–3 人，**强烈不推荐 1 人**；差异点：CUDA 或 Triton。**许可**：Apache-2.0。

### 2.2 SpecForge

**面向 Reasoning / Agentic 负载的投机解码蒸馏与自适应 Serving** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=2.2) ·
SGLang 社区（SpecForge）；Mentor：Kan Wu（SGLang 中国区负责人，中科大）。

- **任务**：固定 target；建中文对话 / 代码与 agent 轨迹 / 长思考三类负载；测通用 draft 的接受长度与
  端到端延迟；用 SpecForge 训专用 draft；给出每类负载的 adaptive speculative decoding 推荐配置。
- **验收**：评委在同一台 Spark 上复现接受长度和端到端加速；开关 speculative decoding 前后 `sgl-eval`
  精度不变；报告每个结论成立的并发与采样参数。
- **交付**：评测集构建脚本、训练配方、评测脚本；draft 权重发布魔搭；分析报告。**代码许可同 SpecForge**。
- **资源**：SpecForge、SpecBundle 已发布 draft、SGLang Speculative / Adaptive Speculative 文档。

### 2.3 Agentic RL 调度

**面向 Agentic RL 的轻量化训推协同调度与一致性保障框架（SGLang × ms-swift / Miles）** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=2.3) ·
Miles 项目；Mentor：Zhichen Zeng（RadixArk MTS，Miles Maintainer）。

- **任务**：固定小模型和任务；基于 SGLang 的 RL 接口（权重热更新、暂停 / 继续生成、按 token 记权重版本）
  搭训推协同框架；比较同步 / 异步采样、权重更新频率、训推资源比。
- **指标**：采样吞吐、策略版本滞后、有效样本比例、达到同等效果的时间。
- **阶段任务**：单机跑通一轮“采样 → 训练 → 同步”，能报出每个样本的权重版本。
- **交付 / 验收**：独立仓库（框架、实验脚本、复现说明）+ 报告；每个样本权重版本可追溯；评委可复现。
- **许可**：Apache-2.0。**已有基础**：SGLang for RL Systems 文档；Miles、ms-swift、verl 仓库。

### 2.4 网站代码生成模型

**基于 Qwen4-35B-A3B 训练网站代码生成模型** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=2.4) ·
Mentor：Yuze Zhao（ms-swift Maintainer，ModelScope 算法工程师）。

- **任务**：构建训练数据（需求描述、参考页面或截图）；训练代码生成模型（SFT / GRPO 等自选）；
  提交训练脚本与模型权重。**禁止超大模型蒸馏**；可选全参或 LoRA。
- **验收**：以未参与训练的需求集，**单次生成**（用户只提交一次需求、无人工干预，允许内部多轮工具调用 / 自动修复）
  网站；按运行效果、美观、需求符合度、缺陷数评分；不得人工修改输出。
- **资源**：官方 twinkle-server（LoRA）或自有 8×80GB+；ms-swift 与 twinkle；参考示例
  `ms-swift/examples/v5/rl/coding/`；Qwen/Qwen4-35B-A3B。
- **交付 / 合入**：训练脚本、数据构建、模型权重；遵循 ms-swift 贡献规范，经 Mentor 评审通过后并入官方示例。
- **许可**：Apache-2.0；数据须可公开。

### 2.5 训推零误差

**面向 RL 后训练的高性能“训推零误差”（0 Mismatch）推理优化与验证框架** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=2.5) ·
vLLM 社区；Mentor：Ao Shen（Inferact / vLLM 核心开发者）。

- **任务**：在 vLLM + verl 上定位并消除训练 / 推理输入差异（Attention、RMSNorm、MoE/GEMM 归约、
  Sampling/Logprobs 等）；实现 batch-invariant / 确定性算子与调度；逼近非确定性 vLLM 吞吐。
  进阶二选一：Lean 4 形式化证明 0 mismatch 的充要条件 / 严格误差上界；或异构硬件（如昇腾 910/950）。
- **验收**：前向 logprobs / 采样分布 **bitwise 0 mismatch** 或达到预定严格误差界；Lean 证明可编译无 sorry；
  同等约束下 rollout 吞吐优于现有确定性基线；一键复现。
- **建议**：2–4 人。**许可**：Apache-2.0。**交付**：独立仓库 / vLLM fork 或插件、脚本、报告。

### 2.6 vLLM 秒级自愈

**告别分钟级冷启动：面向 RL 的 vLLM 秒级自愈与极速热切换引擎** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=2.6) ·
vLLM 社区；Mentor：Ao Shen。

- **公共底座**：剖析并压缩到首个有效 token 的全链路耗时（Zygote / Sleep Mode、编译缓存复用、
  CUDA/HIP Graph 捕获复用、免读盘权重传输）。
- **主攻三选一（多选加分）**：① 故障秒级自愈（供体在线零中断）；② P/D 原地热切换（5–10s 级角色切换）；
  ③ MOPD 专家 Delta 热切换（1–10% 增量权重 + 抢占式调度）。
- **验收**：恢复或切换后全参数 100% 一致、在途请求零报错；MTTR / Switch Latency 等显著优于静态基线；
  纯用户态可移植、可复现。
- **已有基础**：vLLM、Mooncake、ModelExpress；**建议 2–4 人**；**Apache-2.0**。

---

## 方向三 · 推理经济性

### 3.1 会话感知 KV Cache 编排

**基于 SGLang KV Orchestrator 的会话感知 KV Cache 编排** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=3.1) ·
SGLang；Mentor：Zhangheng Huang（SGLang KV Cache 负责人）、Yichi Zhang。

- **任务**：在 `sgl-router` 与 `sgl-kv-orchestrator` 上，基于 **HiCache Linker Mode** 为每段 KV 决策：
  留在 L1 / 从 L1 换出到 L3 / 下一轮前从 L3 预取到 L1。可先用 HiSim，再上真机。
- **可用信息**：Session ID、轮次间隔、前缀复用、缓存压力；**不能用决策时看不到的信息**（评审核代码）。
- **指标**：续轮 TTFT、请求关键路径的 L3 读取量、整体吞吐；与“启用 Linker Mode、关闭会话编排”基线对照。
- **评估**：公开 AgentX Weka 轨迹闭环回放，模型、缓存配额、负载相同。
- **交付**：SGLang fork、策略配置、可复现对照报告。**许可**：Apache-2.0。**Rust + Python**。

### 3.2 Agentic trace + 离线 KV cache 仿真器

**Agentic 负载的 trace 集、回放器与离线 KV Cache 仿真器** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=3.2) ·
SGLang；Mentor：Zhangheng Huang、Yichi Zhang。

- **目标**：不用 GPU 也能可靠研究缓存策略：整理公开 Agentic 轨迹；做闭环回放器；做纯 CPU 离线仿真器，
  与真实 SGLang server 命中率对齐。
- **任务**：
  1. trace 集：基于 AgentX Weka 轨迹整理扩展，兼容 SGLang `bench_serving` 的 `agentic-trace`，
     补齐到达时间戳、工具调用间隔、session id；
  2. 闭环回放：上一轮返回后再发下一轮；对账时支持用记录的 assistant 回复作历史，保证两边看到相同 token；
  3. 离线仿真器：输入 trace + 缓存配置，输出命中率；至少支持 **lru、slru、tlru、priority**；
     优先在 SGLang **HiSim** 上扩展，不重复造轮子；
  4. 阶段任务：回放器 + lru 在 AgentX Weka 上与真实 server 对齐。
- **评分（硬）**：在主办方留出、未公开的轨迹子集上，计算“4 策略 × 若干缓存容量”的每个组合中
  仿真命中率与真实命中率的绝对差，取平均：
  - **及格：平均 ≤ 2 个百分点，且单组合 ≤ 5 个百分点**；
  - **优秀：平均 ≤ 1 个百分点**；及格后按平均误差排名。
- **交付**：独立仓库、trace 集与格式说明、回放器、仿真器、测试、文档；**可 `pip install`**；
  优先在 SGLang HiSim 上扩展（官网首页将本题列为需基于上游仓库 Fork 的题）。
- **已有基础**：AgentX Weka 公开轨迹；SGLang HiSim；`python/sglang/benchmark/datasets/agentic_trace.py`；
  `python/sglang/srt/mem_cache/`；服务器 `cached_tokens` 与 `sglang:cache_hit_rate` 指标。
- **能力**：Python 或 Rust；读得懂 SGLang radix cache 代码；**建议 2–3 人，强烈不推荐 1 人**。
- **许可**：代码 Apache-2.0；trace 沿用 AgentX Weka 许可，新增部分须脱敏、可再分发。

### 3.3 Diffusion 计算资源优化

**Diffusion 模型的计算资源优化** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=3.3) ·
Mentor：段忠杰（ModelScope 算法工程师，DiffSynth-Studio 开发者）。

- **选题四选一**：显存管理（Offload/Onload 等状态、异步加载）、参数量化（EntroPack / Bitsandbytes / Torchao，
  按层敏感度选混合精度）、KV-Cache 压缩（Qwen-Image-2.1 / Vidu-S3 等）、蒸馏加速（OPD / DMD2，1–2 步）。
- **交付**：基于 DiffSynth-Studio 改代码；在**固定硬件**上说明优化了什么、代价是什么；
  在魔搭开发者实践发完整技术报告 + GitHub 代码，互附链接。
- **验收**：看显存 / 内存 / 吞吐 / 延迟的真实收益与质量。**许可**：Apache-2.0。

### 3.4 分布式多级 KV cache 池

**加速 agentic 负载推理的分布式多级 KV cache 池** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=3.4) ·
vLLM 社区 & Mooncake 社区；Mentor：Teng Ma（Mooncake Maintainer）、Yifan Qiao（Inferact MTS，vLLM Maintainer）。

- **目标**：利用 GPU 集群的 HBM、DRAM、SSD，减少 Agentic 多轮重复 prefill，降低首 token 延迟和成本。
- **任务**：分布式 HBM KV 池跨节点、多级存储；缓存放置 / 逐出 / 预取；跑通缓存写入、读取、跨请求复用并对比基线。
- **交付**：Mooncake 与 vLLM 的 fork，与主线基线性能对比。**每两周交流**。**建议 2–4 人**。
- **许可**：Apache-2.0。**门槛**：需要分布式系统 / GPU 内存 / 存储经验与集群。

### 3.5 vLLM Simulator

**面向 Agentic 负载的高保真 vLLM Simulator 与推理成本优化** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=3.5) ·
vLLM 社区；Mentor：Jiangyun Zhu（vLLM Core Maintainer）。

- **目标**：复用 vLLM 原生 Scheduler、KV Cache Manager、Engine Core，在无 GPU 模拟执行下预测性能与成本。
- **任务**：CPU-only 请求调度、缓存分配回收、Prefix Caching、Chunked Prefill、抢占重计算；
  Agentic 多轮 trace 回放（会话依赖、工具间隔、共享前缀、虚拟时钟）；与真实 vLLM 校准；
  用模拟器搜索至少一项配置优化；阶段任务是单模型 / 单硬件 / 一套多轮负载的端到端运行与校准。
- **重点验收**：行为一致性；TTFT / TPOT / 吞吐 / 尾延迟预测误差；模拟速度与 CPU 开销；
  推荐配置的真实收益；与 vLLM 主线兼容性、测试覆盖率。
- **注意**：具体误差容限与性能目标**开题基线后确定**；校准数据与最终验收负载必须独立。
- **交付**：vLLM Simulator、硬件 profiling / 性能预测工具、负载回放、实验记录、测试、文档、复现脚本。
- **建议 2–3 人**；**Apache-2.0**（新增代码）。

---

## 方向四 · 递归自我改进（RSI）

### 4.1 工程推理评测集与 RSI

**工程推理评测集构建与基于 RSI 的能力提升探索** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=4.1) ·
LlamaFactory；Mentor：郑耀威。

- **规模**：首期拟 **8 个物理方向、24 项任务**，以论文为素材；覆盖检索、建模、公式推导、数值仿真、结果解释。
- **评分**：SymPy 符号关系检查 + NumPy/SciPy 数值验证；保留人工复核，不用模型自评替代。
  报告首次通过率、过程分、提示轮次、未见工况泛化。
- **信息边界**：被测模型不得接触题源论文正文 / 图表 / 附录；按来源论文 / 同源题目分组划分 train/dev/test。
- **RSI**：建议 3 轮“候选提出 → 执行反馈 → 验证接纳 → 版本保留 → 跨轮复用”，有无更新、去反馈等对照。
- **交付**：数据集与授权记录、评分程序与复现包、至少 3 个模型 / 配置基线、报告、代码。
  可公开部分托管魔搭数据集；Notebook 可发灵感流。**许可**：代码 Apache-2.0，原创文档 / 题目 CC BY 4.0。

### 4.2 股票专家 Agent 的 RSI

**面向开放世界股票走势预测的投研智能体——递归自我改进与跨周期评测** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=4.2) ·
LlamaFactory；Mentor：郑耀威。

- **规模**：拟 3–5 个行业板块、20–30 只标的、多周期滚动窗口；严格按交易日时间戳对齐，杜绝前视泄露。
- **任务**：开放世界数据管线与时间切分；专家数字分身认知模型与标准化任务包；客观回测与过程验证；
  受控 RSI（经验 / 技能候选 → 历史验证 → 接纳 / 回滚 → 跨周期复用）与消融。
- **指标**：方向准确率、IC / RankIC、模拟组合夏普、最大回撤、归因过程分、风格切换泛化、token / 延迟。
- **建议**：2–3 人；Python、统计 / 时间序列、Agent 框架；可申请更多 Token 与 API 支持（待确认）。
- **许可**：原创代码 Apache-2.0；原创文档 / 评测规范 CC BY 4.0。**必须带“非投资建议”声明**。

### 4.3 Long-Horizon RSI

**Long-Horizon RSI：在长程任务中持续自我改进的 Agent** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=4.3) ·
HKUDS；Mentor：黄超（港大助理教授，HKUDS 负责人）、吴浩哲。

- **只比 harness**；基础模型由平台统一指定并保持权重不变；harness 托管到魔搭。
- **通用任务（客观分 70%）**：两周封闭赛季，平台每天下发长程任务（软件工程、调研、数据分析、
  工具调用 / 运维、多步规划）；任务说明下发时才给；平台只返回对错 / 分数。
- **游戏（客观分 30%）**：7 款公开游戏 + 2 款神秘新游戏，各按排名加权；开发期在
  [AGX](https://agx.cool) 可接入测试。
- **总排名** = 客观分 × 70% + 主观分 × 30%。主观看经验迁移、自我改进、稳定性。
- **关键规则**：2 月 20 日前后冻结版本；冻结后不得人工干预、改代码或补信息；平台统一设 Token / 算力 / 工具额度；
  前后期分差不加分；禁硬编码 / 预置答案 / 篡改日志。
- **交付**：冻结版 harness、复现说明、设计说明、实验结果、个人贡献说明、冻结 commit 链接与托管地址。
  **许可 MIT**；1–3 人。

### 4.4 AIGC 视频的 RSI

**面向 AIGC 视频制作任务的递归自我改进** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=4.4) ·
vLLM 社区；Mentor：汪志鹏、刘红升、姚霖。

- **必须围绕同一类视频任务贯通三层**：Video Harness（基于 OpenDirector 的规划 / 工具编排 / 失败恢复）；
  模型能力扩展（Pika H3 Flex Turbo LoRA，8-step HD；局部编辑、关键帧约束、续写至少一项）；
  有损推理加速（基于 vLLM-Omni，至少组合两类手段；Cache-DiT 可参考）。
- **Eval 四层**：算子级、去噪轨迹 / 片段级、完整视频级、制作任务级；对齐 VBench / VBench-2.0、IVEBench、
  OmniVBench、VAHBench 并扩展。
- **知识库**：结构化、可检索、可追溯；必须实际参与后续方案生成 / 选择并做对照验证。
- **验收重点**：三层贯通、质量与约束、组合增益、端到端成本、Eval 有效性、知识库有效性、跨模型跨任务迁移、
  工程质量；固定 Pika HD 配置与单一制作任务先跑通，至少 3 轮完整反馈迭代；最后独立留出测试。
- **建议 3 人**（算法、推理工程、Harness / 评估）；**新增代码 Apache-2.0**；资源与权重许可按模型卡。

---

## 方向五 · Personal Agent

### 5.1 事件驱动 Personal Agent

**低并发模型下的事件驱动 Personal Agent 框架与高频信号处理** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=5.1) ·
Simplex AI；Mentor：张博（Simplex AI founder）、邢哲宁。

- **Phase 1**：≥3 种不同模态信号源，至少 1 种外部硬件（可用标准回放 / 模拟流）+ 至少 1 种设备本机信号
  + 常见办公消息源；合成高频回放基准；“来一条直接推模型”的基线。
- **Phase 2**：LLM-friendly 事件结构、增量上下文；过滤 / 合并 / 插队 / 汇总；路由（立即 / 晚间汇总 / 静默 / 忽略）；
  非阻塞架构；Chat 自然语言动态改规则。
- **Phase 3**：端到端 Demo、录屏、与基线的完整评测；目标 **Token 降 ≥80%**、不阻塞对话、误打扰率、关键信号延迟。
- **交付**：独立事件驱动 PA 框架（CLI / SDK / Daemon，测试）、多模态 Demo、评测脚本与报告；
  可选向 Linger 提 PR。**许可 MIT 或 Apache-2.0**；2–3 人。
- **资源**：出题方不提供算力或 API 额度；普通个人电脑 + 本地模型（OpenAI 兼容）即可。
  基础仓库：Linger、PolyStrata。

### 5.2 桌面 / 浏览器混合执行引擎

**高速高精度桌面与浏览器混合执行引擎（Computer / Browser Use）** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=5.2) ·
Simplex AI（Linger）；Mentor：张博、宾俊文。

- **任务**：构建 15–30 个任务的可复现标准基准（表单、复杂 DOM、Canvas / 自绘 UI、多标签、弹窗、跨桌面网页）；
  跑通至少 1 条主流基线；实现结构化视图（A11y/DOM 压缩）+ 稀疏视觉兜底 + 结果核验 + 人工接管；
  支持 24K 上下文小模型；消融、对比、端到端视频。
- **验收**：指定基准通过率 **≥90%** 或显著可复现提升；关键写操作无假成功；交互轮次 / 耗时显著降低；
  最小权限 / 焦点隔离 / 人工接管正确；工程检查通过。
- **交付**：可独立编译 / 安装的混合模块（推荐 MCP Server 或 SDK）+ 测试 + 报告 + 视频；
  可向 Linger 提 PR。**建议 2–3 人**；**MIT 或 Apache-2.0**。
- **资源**：出题方不提供算力 / API；普通 macOS 或 Windows、可选 8–24GB 显存、轻量 VLM API。

---

## 方向六 · AI for Science

### 6.1 太阳耀斑因果推理多智能体

**面向太阳耀斑精细化预测及其爆发机理研究的时序因果推理多智能体系统** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=6.1) ·
国家天文台 × 他山科学智能社区；Mentor：林佳本、邵明福。

- **任务**：以真实太阳磁场观测时间序列为输入，观测分析 → 假设生成 → 机理推演 → 预测验证的多智能体闭环；
  时序因果发现、反事实推断；根据偏差与物理一致性自我改进。
- **评分**：**客观 15%**：JW-FD V2 官方划分，未来 24h M1.0+ 耀斑二分类，按 **TSS** 评价；
  **专家 85%**：预测研究 20%、因果 / 机理 25%、多智能体系统 25%、科学创新 10%、开源可复现 5%。
- **资源**：JW-FD V2 数据集（DOI `10.57760/sciencedb.019mg`）、相关论文、GitHub `Xiaoxuan-1/JW-FD`。
- **交付**：完整源码、环境、技术报告、实验与运行记录、复现脚本、贡献说明。鼓励开源共建。
- **禁止**：数据泄漏、使用未来信息、伪造结果。

### 6.2 巡天候选体筛选与观测规划

**面向空间巡天候选体筛选与后随观测规划的 Agent Harness 系统** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=6.2) ·
中国科学院大学天文与空间科学学院 × 他山科学智能社区；Mentor：欧仕刚、张健。

- **任务**：针对凌星系外行星与休眠黑洞两类场景，基于 Gaia DR4 空间巡天数据（光变、天体测量等），做
  清洗 / 拟合、剔除假阳性、在有限望远镜机时下选优、融合后随光谱结果修正判断，并输出优先级清单和参数预测。
- **验收**：基于定量评测集评估（具体细则由导师提供）；与常用开源处理流程定量对比。
- **资源**：课题指导教师提供数据集与方法建议。**建议 2–3 人**。**鼓励开源共建**。

### 6.3 Lean 4 定理证明

**让开源小模型学会用 Lean 4 形式化证明解决数学高难题** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=6.3) ·
PyTRIO × 他山科学智能社区；Mentor：宋志学、林泽毅。

- **模型**：Qwen3.5-4B 统一底座；训练“定理—证明”样本（SFT）或用 Lean 验证反馈做 RL；
  也可训练“看报错改证明”。
- **资源**：统一基座、开发题集、训练基线；训练 / 推理用 **PyTRIO 远程算力**，Lean 验证本地 CPU，额度赛前公告。
- **交付**：训练后开源模型 + 训练代码（如有）。**建议 2–3 人**，至少 1 人能读基础 Lean 4。

---

## 方向七 · 端侧 AI（Edge AI）

### 7.1 LiteRT 低比特量化与异构加速

**端侧新一代大模型 LiteRT 低比特量化与异构加速引擎** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=7.1) ·
Google LiteRT；Mentor：Weiyi Wang（LiteRT AOT Lead）、Jingjiang Li（Runtime Lead）。

- **三条路径任选 / 组合**：低比特自动混合精度量化 + 桌面异构算子；受限内存超大模型（MoE / PLE）流式推理
  与预测预取；前沿新架构（Looped Transformer、多模态 / 全模态、MTP）高效端侧实现。
- **资源基础**：LiteRT、LiteRT-LM、LiteRT Quantizer；参照模型、评测集、硬件约束开题确认。
- **交付**：独立开源组件，在固定硬件与主流基线对比吞吐、延迟、内存、精度。

### 7.2 LiteRT 多 Agent 并发服务

**面向 AI 桌面的 LiteRT 多 Agent 并发推理服务与端云协同** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=7.2) ·
Google LiteRT；Mentor：Changming Sun（LiteRT TL）、Shuangfeng Li（AI Edge DevX TL）。

- **任务**：基于 LiteRT / LiteRT-LM 构建本地多 Agent 并发服务层：连续批处理、并行子 Agent、共享前缀 KV 复用；
  端云混合路由；可复现 Agentic 评测基准。
- **指标**：并发吞吐、TTFT、内存占用、云端卸载率、任务质量（同桌面硬件）。
- **资源**：LiteRT、LiteRT-LM；具体参照模型 / 任务 / 细则开题确认。

### 7.3 端侧 MoE 专家流式推理

**端侧 MoE 专家流式推理的软硬协同优化** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=7.3) ·
面壁智能；Mentor：蔡天驰。

- **问题**：端侧 MoE 的瓶颈是存储带宽（专家经 SSD 流式读取），需要统一度量、可复用 trace 格式与离线仿真手段。
- **参照模型**：MiniCPM-V 4.7（256 专家 / top-8）与 MiniCPM5-15B-A2.5B（160 专家 / top-16），可自选具路由结构的
  MoE 并说明对应关系；16GB+ 笔记本即可，出题方可提供 Apple Silicon Mac 验证。
- **工作**：逐 token 专家访问记录可观测；离线仿真并与实机校准；调度 / 预取优化；固定条件下输出逐 token 一致；
  两种几何结构上给结果。
- **资源**：`llama.cpp-omni`（LES runtime、`tools/moe/`、`docs/les/`）；LES 格式 GGUF 模型；参照 trace / 评测集。
- **交付**：可观测与仿真工具、策略实现与对比脚本、技术报告（魔搭开发者实践）、引擎 PR（DCO）。
  **Apache-2.0**；C++/Python/性能分析。

---

## 方向八 · 大模型数据

### 8.1 Agent 长程推理数据工具

**构建 Agent 长程推理数据的开源工具** ·
[官网](https://modelscope.cn/active/AIHT2027?topic=8.1) ·
北京大学 DCAI 课题组；Mentor：张文涛（北大研究员、博导，OpenDCAI Maintainer）。

- **任务**：选一个真实科研 / 办公 / 工业场景，把真实工作空间转成可重置的 Agent 任务；
  用参考流程确认可完成、可核验；让 Agent 从同一起点独立执行；输出 **Workspace2Dataset**（训练数据）
  与 **Workspace2Bench**（固定版本任务 + 环境 + 评分）。
- **五项交付**：开源工具；可重置任务包（来源授权、起始文件、依赖、重置、产物、判据）；
  Agent 实际轨迹与产物；自动验证脚本与评分样例；基线结果（模型 / 版本 / 预算 / 尝试数，失败分类）。
- **验收**：干净环境重置并回放；同场景换材料；用正确结果 / 合理替代解法 / 典型错例试评，核对分项证据。
- **资源**：DataFlow 公开算子与流水线、文档、DataFlow-WebUI / Harness。**新增代码建议 Apache-2.0**；
  数据按来源授权。**1–3 人**；基础理工背景 + Agent / 科学计算 / 工程软件经验之一。
