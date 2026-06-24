# Wiki Log

时间导向日志。记录 ingest、query、lint 和维护事件。

## [2026-06-24] setup | Initialize minimal LLM Wiki

- 建立 `raw/`、`wiki/` 和 `.llm-wiki/` 三层结构。
- 建立 `wiki/index.md` 和 `wiki/log.md`。
- 保留 Git Hook 作为可选 Agent 触发入口。

## [2026-06-24] maintenance | Simplify wiki scaffold

- 移除示例技术栈页面、MkDocs 配置和额外模板。
- 将仓库收敛为 raw sources、compiled wiki、schema/prompt 三层核心。
