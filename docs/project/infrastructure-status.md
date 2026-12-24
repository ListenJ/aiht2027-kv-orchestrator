# 基础设施状态（Bootstrap）

记录时间：**2026-12-24**。这是仓库与 CI/CD 的实况，不是计划。

## 已上线

| 项目 | 地址 / 状态 |
|---|---|
| GitHub 仓库（public） | <https://github.com/ListenJ/aiht2027-kvsim> |
| 文档站（GitHub Pages） | <https://listenj.github.io/aiht2027-kvsim/> |
| Release v0.1.0 | <https://github.com/ListenJ/aiht2027-kvsim/releases/tag/v0.1.0>，附 wheel + sdist |
| 默认分支 | `main` |
| 主分支保护 | 需要 `lint / type / docs` 与 `build sdist + wheel` 检查通过；管理员可绕过 |
| Actions 默认权限 | read-only；工作流内按需显式提权 |
| Dependabot | 已合并第一批 GitHub Actions 大版本升级（checkout v7 等） |

## 工作流

| Workflow | 触发 | 最新结果 |
|---|---|---|
| CI | push main / PR / 手动 | ✅ 通过；lint、mypy、4 个测试矩阵、build、wheel smoke test |
| Docs | main 文档路径 / 手动 | ✅ 通过并部署 Pages |
| Release | tag `v*.*.*` | ✅ v0.1.0 已发布，2 个产物 |
| ModelScope Sync | push main / 手动 | ✅ 通过但**优雅跳过**：尚无 `MODELSCOPE_TOKEN` secret |

CI 的测试矩阵：Ubuntu × Python 3.11/3.12/3.13 + Windows × Python 3.12。

## 尚未完成：魔搭镜像

- 目标仓库：`dandelion154/aiht2027-kvsim`（**目前还不存在**，页面是 404）。
- 本机现有魔搭凭据（`~/.modelscope/credentials/api_token`）可以读、可以调 `/api/v1/login`，
  但对创建 / 列举仓库返回 `401 Operation not allowed: the current token no longer supports this operations`；
  用同一令牌建立的网页会话也未登录。
- 因此没有把只能读的令牌写入 GitHub Secret，也没有伪造“已双平台开源”。
- 恢复步骤（需要人工在魔搭网页登录一次）：
  1. 打开 <https://modelscope.cn/models/create>（或首页“创建模型”），创建
     `dandelion154/aiht2027-kvsim`，public、Apache-2.0、描述可用
     “AIHT 2027 Track 3.2 — agentic trace, closed-loop replay, offline KV-cache simulator”；
  2. 在同一账号生成可写的统一访问令牌（Access Token）；
  3. 在 GitHub 仓库 Settings → Secrets and variables → Actions 新建 `MODELSCOPE_TOKEN`；
  4. 手动运行 `ModelScope Sync` workflow（或向 main 推一次）。
- 同步目标 URL 已按官方格式设为
  `https://oauth2:<token>@modelscope.cn/models/dandelion154/aiht2027-kvsim.git`，
  推送到 `master`（公开魔搭仓库的默认分支是 `master`）。
- 创建仓库后要补：README 的 Open in ModelScope 徽章、pyproject 项目 URL、魔搭 Model Card 反向链接。

## 尚未完成：赛事报名

- 截至 2026-12-24 **没有提交任何报名**。报名表需要每位成员的个人信息、魔搭个人主页、
  主选 3.2 / 备选 3.5、团队提案；不能替用户编造。
- 报名截止 **2027-01-10 18:00（北京时间）**。
- 模板与提案见 [报名信息模板](../team/registration-form-template.md) 与
  [3.2 提案草稿](proposal-3.2.md)。

