# 参与改善 / Contributing

欢迎下载者加入改善过程。这是一个开放的、希望不断进化的项目。

## 你可以做什么 / What you can do

1. **改进红线闸**：补充 / 修正 `skills/low-floor-merchant/scripts/redline_check.py` 里的关键词与判定逻辑（减少假阳性与漏判）。
2. **扩充回归样本**：向 `skills/low-floor-merchant/tests/redline_samples.json` 增加 flag / warn / pass 样本，覆盖更多语言与表述。
3. **完善分析细则**：打磨 `references/dimensions.md`（六维透镜）与 `references/red-lines.md`（红线条文）。
4. **改进中英双语**：修正翻译、补全触发词、增加其他语言版本。
5. **报告问题**：提交误判案例、逻辑漏洞、文档错误。

## 工作流 / Workflow

1. Fork 本仓库。
2. 新建分支：`git checkout -b feat/你的改进`。
3. 修改并自测：

   ```bash
   python skills/low-floor-merchant/scripts/redline_check.py skills/low-floor-merchant/tests/redline_samples.json
   ```

   确认 flag / warn / pass 全对、`leakage_ids` 为空。

4. 提交 Pull Request，附上改动说明与测试结果。

## 提交规范 / Commit style

- 提交信息简短，说明「做了什么 / 为什么」。
- 一次 PR 聚焦一个主题，便于 review。
- 不要提交 `__pycache__`、运行产物或任何密钥。

## 行为准则 / Code of conduct

保持建设性与尊重；改动不得弱化红线，也不得把红线内容用于绕过或滥用。
