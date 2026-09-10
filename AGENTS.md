# AGENTS.md — 安装指引（给 AI 助手）

本文件指导你把仓库中的 **write-tech-doc** skill 安装到用户指定的目标项目。

## 安装步骤

1. 确认目标项目根目录（含 `package.json` / `pyproject.toml` / `.git` 等标志的目录；无法确定时先问用户，不要猜）。
2. 在目标项目下创建目录 `.trae/skills/write-tech-doc/`。
3. 将本仓库的 `skills/write-tech-doc/SKILL.md` **原样复制**到该目录，不得改写 frontmatter（`name`、`description`）或正文中的规则。
4. 安装前校验：
   - 目标项目若已存在同名 skill，先询问用户：覆盖、跳过还是换名安装。
   - 复制后确认文件以 YAML frontmatter 开头，且 `name: "write-tech-doc"` 存在。
5. 告知用户：安装完成，新开会话后用自然语言即可触发（如"帮我写架构文档"）。

## 文件来源

- 本地安装：`<本仓库根目录>/skills/write-tech-doc/SKILL.md`
- 远程安装：先 `git clone` 或下载仓库 zip，再取同一路径的文件。
- 禁止凭记忆重写或"优化" SKILL.md 内容；必须逐字复制实际文件。

## 卸载

删除 `<目标项目>/.trae/skills/write-tech-doc/` 目录即可。skill 不产生配置文件、环境变量或全局改动，无其他清理动作。

## 边界

- 只安装 skill 本身。不要在目标项目中提前创建 `docs/`、`data/` 等目录——这些由 skill 在实际写文档时按需创建。
- 默认安装到项目级 `.trae/skills/`；仅当用户明确要求时才安装到全局 skills 目录。
