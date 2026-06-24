# Raw Sources

`raw/` 保存原始资料：文章、论文、会议记录、截图、音频转写、需求文档等。

## Rules

- 原始资料是 source of truth，Agent 可以读取，但不要直接改写。
- 如果需要修正来源，请新增修订版文件，而不是覆盖旧文件。
- 图片和附件放入 `raw/assets/`，Markdown 中可以引用相对路径。
- 每次 ingest 后，Agent 应更新 `wiki/index.md` 和 `wiki/log.md`。
