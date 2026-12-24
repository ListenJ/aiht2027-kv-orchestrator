# Security Policy

请不要在公开 issue 中报告安全漏洞或粘贴任何凭据。

## 不进入仓库的敏感信息

- 魔搭 / GitHub / 各模型 API 的 token、cookie、带 token 的 URL；
- 真实手机号、邮箱、微信号等个人隐私；
- 未授权的数据、论文全文 / 图表、企业内部材料；
- 未公开的留出测试集、答案与评测配置。

## 凭据使用

- 本地 token 只放在环境变量 / `~/.modelscope/credentials` 等不进 Git 的位置；
- GitHub Actions 的 token 放在 Repository secrets（如 `MODELSCOPE_TOKEN`），只在 workflow 中通过 `env` 使用；
- 若怀疑 token 泄露：立即在对应平台撤销并重新生成，然后检查 GitHub Secret 与 workflow 日志。

## 上报

如发现仓库或 workflow 有安全问题，请私下联系仓库维护者（GitHub: @ListenJ），不要公开披露。
