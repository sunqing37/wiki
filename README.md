# LLM Wiki

一个极简的 **Git + Markdown LLM Wiki**。

目标不是先做完整站点、向量库或知识图谱，而是保留三个稳定层次：

```text
raw/                 # 原始资料：不可变 source of truth
wiki/                # 编译后的知识：由人和 Agent 维护
.llm-wiki/           # Schema / Prompt：约束 Agent 如何维护 Wiki
```

## 工作流

```text
新增 raw 资料或提交代码
    ↓
Agent 读取 .llm-wiki/SCHEMA.md 和 .llm-wiki/PROMPT.md
    ↓
Agent 更新 wiki 页面、wiki/index.md、wiki/log.md
    ↓
Git 记录所有变更
```

## 最小文件

| Path | Purpose |
| --- | --- |
| `raw/README.md` | 原始资料放置规则。 |
| `wiki/README.md` | Wiki 入口。 |
| `wiki/index.md` | 内容导向索引。 |
| `wiki/log.md` | 时间导向维护日志。 |
| `.llm-wiki/SCHEMA.md` | Wiki 结构和操作约定。 |
| `.llm-wiki/PROMPT.md` | Agent 固定 Prompt。 |
| `.githooks/post-commit` | 可选：提交后提示或调用 Agent。 |
| `scripts/install_hooks.py` | 可选：安装 Git Hook。 |

## 使用方式

安装 Hook：

```bash
python scripts/install_hooks.py
```

可选配置 Agent 命令：

```bash
git config llm-wiki.agentCommand 'codex --prompt-file .llm-wiki/PROMPT.md'
```

## 维护约定

- `raw/` 保存原始资料，尽量不改写旧资料。
- `wiki/` 保存整理后的知识页面。
- 新增或更新 Wiki 页面时，同步更新 `wiki/index.md`。
- 每次 ingest、query、lint 或维护后，追加 `wiki/log.md`。
- 优先使用 Wiki Link，例如 `[[SomeConcept]]`。
