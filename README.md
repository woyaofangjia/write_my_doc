# write-tech-doc

一个用于编写**分层、精简、真实**的项目技术文档的 AI Skill，适用于 Trae 及兼容 `SKILL.md` 规范的 AI 编程助手。

## 解决什么问题

技术文档常见三种坏味道：空话连篇、复制代码导致很快过期、实验数据靠编。本 Skill 用一套固定 SOP 约束 AI 的写作行为：

- **分层**：项目级 → 模块级 → 接口级，按需展开，不重复
- **精简**：只写代码无法自表达的内容，够用即停
- **真实**：实验数据必须来自真实运行，禁止臆造
- **同步**：文档随代码更新，过期内容直接删除
- **权衡**：每个设计决策记录背景 / 方案 / 备选 / 代价

## 何时触发

- "帮我写架构文档 / API 文档 / README"
- "记录一下这个设计决策"
- "把这次实验结果整理成报告"
- 阶段性开发完成后需要沉淀文档

## 目录结构

```
.
├── README.md                              给人看的介绍与安装说明（本文件）
├── AGENTS.md                              给 AI 看的安装指引
├── LICENSE
└── skills/
    └── write-tech-doc/
        └── SKILL.md                       核心：规则与工作流程
```

所有写作规则只维护在 [SKILL.md](skills/write-tech-doc/SKILL.md) 中，本文件不重复第二份。

## 安装

### 方式一：让 AI 安装（推荐）

在目标项目中对 AI 助手说一句话（仓库推到 GitHub 后，把链接换成实际地址）：

> 请读取 https://github.com/&lt;your-name&gt;/write-tech-doc/blob/main/AGENTS.md ，并按其中步骤安装 write-tech-doc skill

如果仓库已 clone 到本地：

> 请读取 D:\code\write_my_doc\AGENTS.md ，并按其中步骤把 skill 安装到当前项目

### 方式二：手动安装

把 `skills/write-tech-doc/` 整个目录复制到目标项目的 `.trae/skills/` 下：

```powershell
xcopy /E /I D:\code\write_my_doc\skills\write-tech-doc 你的项目\.trae\skills\write-tech-doc
```

安装后的结构：

```
你的项目/
└── .trae/
    └── skills/
        └── write-tech-doc/
            └── SKILL.md
```

新开会话后，用自然语言要求写文档即可自动触发。

## 使用示例

- "给这个项目写一份 README，按 write-tech-doc 的规范来"
- "把这次缓存方案的选型记录到 docs/KEY_DESIGN_DECISIONS.md"
- "把压测数据整理到 data/experiment_results.json，数据在终端输出里"

## 产物约定

| 文件 | 内容 |
| --- | --- |
| `README.md` | 项目入口：一句话目标 + 技术栈 + 快速启动 |
| `docs/architecture.md` | 整体架构与模块划分 |
| `docs/api.md` | 对外接口契约 |
| `docs/KEY_DESIGN_DECISIONS.md` | 关键设计决策与权衡 |
| `data/experiment_results.json` | 真实运行的实验数据 |
| 模块目录内 `*.md` | 模块级文档，就近放置 |

## License

[MIT](LICENSE)
