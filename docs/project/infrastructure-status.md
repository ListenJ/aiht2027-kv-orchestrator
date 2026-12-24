# 基础设施状态（3.1 bootstrap）

记录时间：**2026-12-24**。这是仓库与 CI/CD 的实况，不是计划。

## 已上线

| 项目 | 地址 / 状态 |
|---|---|
| GitHub 仓库（public，已改名） | <https://github.com/ListenJ/aiht2027-kv-orchestrator> |
| 文档站（GitHub Pages） | <https://listenj.github.io/aiht2027-kv-orchestrator/> |
| Release | v0.2.0（3.1 bootstrap；成功发布后见 Releases） |
| 默认分支 | `main` |
| 主分支保护 | 需要 `lint / type / docs` 与 `build sdist + wheel` 检查通过；管理员可绕过 |
| Actions 默认权限 | read-only；工作流内按需显式提权 |
| Dependabot | 已合并第一批 GitHub Actions 大版本升级（checkout v7 等） |

> 之前的 `aiht2027-kvsim` 仓库名、v0.1.x 的 3.2 预研发布与 tag 已撤回删除。
> 旧链接中 GitHub 会重定向，但文档站旧 URL 不会；请使用上方新 URL。

## 工作流

| Workflow | 触发 | 最新结果 |
|---|---|---|
| CI | push main / PR / 手动 | 需要本次 3.1 对齐提交通过（lint / mypy / 4 个测试矩阵 / build / wheel smoke / docs） |
| Docs | main 文档路径 / 手动 | 对齐提交后部署新文档站 |
| Release | tag `v*.*.*` | v0.2.0 由 release workflow 构建并发布 |
| ModelScope Sync | push main / 手动 | 优雅跳过：尚无 `MODELSCOPE_TOKEN` secret |

CI 测试矩阵：Ubuntu × Python 3.11/3.12/3.13 + Windows × Python 3.12。

## 报名状态（用户截图，2026-12-24 02:50:43）

- 报名方式：**个人报名**（1 人）
- 主选：**3.1 基于 SGLang KV Orchestrator 的会话感知 KV Cache 编排** — **审核中**
- 备选 1：**5.2 高速高精度桌面与浏览器混合执行引擎（Computer / Browser Use）** — **未送审**
- 阶段材料：立项材料初筛通过后开放；中期报告立项通过后开放；结项报告 3 月中旬（至少 1 个魔搭链接，GitHub 选填）
- **按用户要求：审核完成前不开始目标实现。** 仓库当前只有占位 CLI（`kvorch status`），没有策略代码。

## 尚未完成：魔搭镜像

- 目标仓库：`dandelion154/aiht2027-kv-orchestrator`（**目前还不存在**）。
- 本机现有魔搭凭据可以读取 / 调 `/api/v1/login`，但创建 / 列举仓库返回
  `401 Operation not allowed: the current token no longer supports this operations`；
  用同一令牌建立的网页会话也未登录。
- 没有把只能读的令牌写入 GitHub Secret，也没有伪造“已双平台开源”。
- 恢复步骤（需要人工在魔搭网页登录一次）：
  1. 在魔搭网页创建 `dandelion154/aiht2027-kv-orchestrator`，public、Apache-2.0，
     描述可使用 “AIHT 2027 Track 3.1 — session-aware KV Cache orchestration for SGLang”；
  2. 在同一账号生成可写的统一访问令牌（Access Token）；
  3. 在 GitHub 仓库 Settings → Secrets and variables → Actions 新建 `MODELSCOPE_TOKEN`；
  4. 手动运行 `ModelScope Sync` workflow（或向 main 推一次）。
- 同步目标 URL 已按官方格式设为
  `https://oauth2:<token>@modelscope.cn/models/dandelion154/aiht2027-kv-orchestrator.git`，
  推送到 `master`（公开魔搭仓库的默认分支是 `master`）。
- 创建仓库后要补：README 的 Open in ModelScope 徽章、pyproject 项目 URL、魔搭 Model Card 反向链接。

## 报名期间的人工事项

- 关注 ModelScope 站内消息 / 手机 / 邮箱 / 课题群通知（初筛预计 2027-01 中下旬）。
- 若审核通过：按 [路线图](roadmap.md) 与 Mentor 开题；之前不启动目标实现。
- 若审核未通过：等待官方对备选 / 后续流程的通知，不自行开工。
