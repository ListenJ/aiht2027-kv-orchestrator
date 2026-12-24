# Changelog

格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)；版本遵循语义化版本。

## [Unreleased]

## [0.2.0] - 2026-12-24

### Changed

- 按真实报名截图更正：**个人报名；主选 3.1（审核中）；备选 5.2（未送审）**
- 仓库改名为 `aiht2027-kv-orchestrator`；文档站改为
  `https://listenj.github.io/aiht2027-kv-orchestrator/`
- 新增 3.1 报名提案与题目理解、技术预案、路线图、报名状态记录
- 新增 ADR-0001（3.1 / 5.2、审核期暂停实现）
- 代码包改为 `aiht2027_kv_orchestrator` 的最小占位包 + `kvorch status`；
  **明确不实现目标，等审核通过后再开始**
- ModelScope Sync 目标改为 `dandelion154/aiht2027-kv-orchestrator`
- 移除旧 3.2 的 `agentic_kvsim` 代码、测试、提案、架构与路线图
- 撤回错误的 3.2 / 3.5 选型声明

### Removed

- 旧 v0.1.x 的错课题发布与 tag（已从 GitHub Releases 删除；Git 历史保留）
- 旧 `examples/mini_trace.json`

## [0.1.1] - 2026-12-24

> 历史记录：这是看到报名截图之前的探索性 bootstrap，按 3.2 误设，已被 0.2.0 取代。

- ModelScope Sync：按官方 token URL 格式并推送到 `master`；未配置 secret 时跳过
- 新增基础设施状态页

## [0.1.0] - 2026-12-24

> 历史记录：这是看到报名截图之前的探索性 bootstrap，按 3.2 误设，已被 0.2.0 取代。

- 赛事调研：赛事总览、26 道课题速览、提交通道、资源地图、来源记录
- 初始 CI、Docs、Release、Dependabot 与文档站
