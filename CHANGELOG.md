# Changelog

格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)；版本遵循语义化版本。

## [Unreleased]

## [0.1.1] - 2026-12-24

### Changed

- ModelScope Sync：遵循官方 token URL 格式（`oauth2` + `modelscope.cn`），推送到默认分支 `master`；
  未配置 `MODELSCOPE_TOKEN` 时优雅跳过
- 文档明确标注魔搭镜像仓库尚待创建（当前令牌只读），不发布 404 链接
- 新增基础设施状态页，记录已上线设施、分支保护与阻塞项

## [0.1.0] - 2026-12-24

### Added

- 赛事调研：赛事总览、26 道课题速览、提交通道、资源地图、来源记录
- 课题决策 ADR：主选 3.2、备选 3.5
- 3.2 提案草稿、技术架构、路线图、团队分工与报名模板
- Trace v0.1：dataclass、校验、加载、序列化、统计与 `kvsim` CLI
- GitHub Actions：CI、Docs（Pages）、Release、ModelScope Sync；Dependabot
- 文档站（MkDocs Material）
- 分支保护：要求 lint / build 检查；Actions 默认 read-only 权限
