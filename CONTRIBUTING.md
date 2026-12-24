# Contributing

欢迎为 **AIHT 2027 课题 3.1（SGLang KV Orchestrator 会话感知 KV Cache 编排）** 提交 issue 或 PR。
当前报名审核中，目标实现暂停；先只做文档、CI、仓库维护类改动。

## 开发流程

1. 开 issue 或在已有 issue 下评论，说明问题 / 预期 / 验收方式；
2. 从 `main` 切分支：`feat/<topic>`、`fix/<topic>`、`exp/<topic>`；
3. 小步提交，commit 可用 `feat:` / `fix:` / `docs:` / `infra:` / `exp:` / `data:` / `chore:` 前缀；
4. 本地跑：

   ```bash
   pytest
   ruff check .
   ruff format --check .
   mypy src
   mkdocs build --strict
   ```

5. 开 PR，填写模板；CI 全绿后由维护者合并。

## 实验贡献

- 实验必须写清：代码版本、命令、配置、硬件、随机种子、原始输出位置；
- 失败结果也保留；
- 不要提交大文件、模型权重、原始数据或任何 token / cookie / 个人隐私；
- 数据与模型放魔搭 Hub，README / Card 里写清来源与许可。

**审核通过前不提交策略实现、不创建 SGLang fork、不跑比赛实验。**

## 代码风格

- Python 3.11+，stdlib 优先；
- `ruff` 格式化 + lint，`mypy --strict` 通过；
- 新功能必须有测试；修复 bug 必须加一个最小回归用例；
- 文档改动需在 `mkdocs build --strict` 下通过。

## 无真实个人数据

报名状态在 `docs/team/registration-status.md`。真实姓名、手机号、微信号、邮箱不要进公开仓库。
