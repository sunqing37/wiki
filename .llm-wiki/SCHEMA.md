# LLM Wiki Schema

本文件定义 Agent 维护 Wiki 的最小结构约定。

## Layers

1. `raw/`：原始资料层。资料是 source of truth，默认不可变。
2. `wiki/`：编译知识层。Agent 在这里创建、更新、交叉引用和去重。
3. `.llm-wiki/`：规则层。保存 schema 和 prompt。

## Required Files

- `wiki/README.md`：Wiki 入口。
- `wiki/index.md`：内容导向索引。
- `wiki/log.md`：时间导向日志。

## Operations

### Ingest

1. 读取 `raw/` 或 Git diff 中的新信息。
2. 提炼长期有用的事实、决策、问题和关系。
3. 更新或创建 Wiki 页面。
4. 更新 `wiki/index.md`。
5. 追加 `wiki/log.md`。

### Query

1. 先读取 `wiki/index.md` 找相关页面。
2. 阅读相关页面并回答。
3. 若回答形成可复用知识，写回 Wiki。
4. 追加 `wiki/log.md`。

### Lint

检查：

- 互相矛盾的页面。
- 过时结论。
- 孤立页面。
- 缺少交叉引用的页面。
- 被频繁提到但没有独立页面的概念。

## Link Convention

优先使用 Wiki Link：`[[SomeConcept]]`。
