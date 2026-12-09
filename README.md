# standard-file-structure

> 给 AI 编程助手用的一套项目目录结构标准：新建项目时搭好固定的文件夹骨架，之后每个文件放在哪、怎么登记都有固定答案，你得到的是一个任何人、任何 AI 都能很快找到东西的项目。

📖 English: [README.en.md](./README.en.md)

```bash
npx skills add SEAMAN9000/standard-file-structure -g
```

## 什么时候用

和 AI 一起做项目，时间一长常见三种情况：成品每次放在不同的位置，回头找不到；每个项目一套自己的文件夹逻辑，换个项目要重新适应；项目最外层堆满零散文件，文件夹名字各取各的（`data`、`reference`、`drafts` 说的是同一类东西）。这个 skill 定一套很小的标准，并把规则写进项目自己的说明文件，让 AI 每次打开项目都照同一套结构放文件。

它只管两件事：文件放在哪个文件夹；怎么登记才找得到。文件内容怎么写、用什么工具写，它都不管。

边界：本 skill 只保证文件找得到，不保证它们会被主动读。`brief/`、`plan/`、`log/` 只是固定的存放位置，AI 不会因为装了本 skill 就在每次开工前自动去读目标、计划和记录；需要这样做的话，请在项目说明文件里另写一句要求，或配合其他工具。

✅ 适合：

- 要新建一个项目，希望它从第一天起就有固定的结构。
- 拿到一个文件，不确定该放进哪个文件夹。
- 想检查一个项目的最外层是否干净、文件夹是否都登记了。
- 同一个项目要让多种 AI 编程工具一起参与，需要它们遵守同一套放文件的规则。

❌ 不适合：

- 只想了解或修改某一个文件的内容：直接让 AI 读那个文件。
- 要设计功能、写代码或写文档：这些归各自的 skill，本 skill 只决定产出放在哪。
- 要把项目清理后发给别人或上传到 GitHub：这是发布流程，用专门做脱敏和发布的工具。
- 要管理项目进度、阶段、待办：用项目管理类的工具，它们的记录按本标准放进 `log/` 即可。

## 用起来长什么样

下面是一次在 Claude Code 上真实使用的记录。「用户：」后面是用户说的话，「AI：」后面是 AI 的回复。

```text
用户：新建项目，叫 reading-notes，用来整理我的读书笔记。

AI：项目建好了，里面有四样东西：

    reading-notes/
    ├─ PROJECT.md   登记文件，记着每个文件夹在哪、放什么
    ├─ AGENTS.md    给所有 AI 助手的文件结构规则
    ├─ CLAUDE.md    只有一行，指向 AGENTS.md
    └─ output/      成品放这里

    其他文件夹先不建，用到哪个再建哪个。
    检查通过：有 output/，最外层干净，文件夹和成品版本都已登记，AI 说明文件已连到规则。

用户：我下载了三篇论文的 PDF，这个文件放哪？

AI：它们是从外面拿来、不会改动的素材，放 resource/。
    这个文件夹之前没有，我新建了它，把三个 PDF 放了进去，
    并在 PROJECT.md 的登记表里加了一行：

    resource: 外来素材：下载的论文 PDF（只读）

    检查通过：有 output/，最外层干净，文件夹和成品版本都已登记，AI 说明文件已连到规则。
```

每次都一样的部分：新建项目时生成的那几样东西（Claude Code 上是这四样；Codex CLI 和 OpenCode 上没有 `CLAUDE.md`，是三样）、文件夹的固定名字、新建文件夹时同时登记。会变的部分：项目名、登记表里的说明文字、用到哪些文件夹。

用户的操作：说一句话新建项目；之后有文件不知道放哪时问一句。

## Runtime 支持

### ✅ Claude Code

- 安装位置：`~/.claude/skills/standard-file-structure/`（所有项目可用）或项目内的 `.claude/skills/standard-file-structure/`。
- 项目说明文件：Claude Code 读 `CLAUDE.md`。本 skill 把规则写进 `AGENTS.md`，并在 `CLAUDE.md` 里放一行 `@AGENTS.md` 引用过去。
- 触发：说的话与 skill 的使用情形相符时自动调用；也可以输入 `/standard-file-structure`。
- 可选的自动检查：可以把检查脚本设成每次对话结束时自动运行，设置方法写在 `SKILL.md` 的「检查脚本」一节。

### ✅ Codex CLI

- 安装位置：`~/.agents/skills/standard-file-structure/` 或项目内的 `.agents/skills/standard-file-structure/`。
- 项目说明文件：`AGENTS.md`，规则直接写在里面。
- 触发：说的话与 skill 的使用情形相符时自动调用。
- 检查脚本手动运行，命令见「跑完之后」。

### ✅ OpenCode

- 安装位置：`~/.config/opencode/skills/standard-file-structure/` 或项目内的 `.agents/skills/standard-file-structure/`。
- 项目说明文件：`AGENTS.md`，规则直接写在里面。
- 触发：说的话与 skill 的使用情形相符时自动调用。
- 检查脚本手动运行，命令见「跑完之后」。

三个工具的差异只有两处：Claude Code 多一份只有一行的 `CLAUDE.md`；对话结束时自动检查的设置只在 Claude Code 上提供。检查脚本需要本机有 Python 3。

## 安装

### 一键安装

```bash
npx skills add SEAMAN9000/standard-file-structure -g
```

需要先装好 Node.js。`-g` 表示装到用户全局，对所有项目可用；这个 skill 是所有项目共用的约定，建议这样装。去掉 `-g` 则只装到当前项目；加 `-a <工具名>` 只装给指定的工具。安装器会检测本机装了哪些 AI 编程工具，并装到各自的位置。

### 手动安装

需要先装好 git。下面的命令是 macOS 和 Linux 的写法；Windows 请在 Git Bash 里运行。

#### Claude Code

```bash
git clone https://github.com/SEAMAN9000/standard-file-structure.git
mkdir -p ~/.claude/skills
cp -r standard-file-structure/skills/standard-file-structure ~/.claude/skills/
```

确认装上了：`ls ~/.claude/skills/standard-file-structure/SKILL.md` 能列出这个文件；新开一次对话，输入 `/` 能看到 `standard-file-structure`。

#### Codex CLI

```bash
git clone https://github.com/SEAMAN9000/standard-file-structure.git
mkdir -p ~/.agents/skills
cp -r standard-file-structure/skills/standard-file-structure ~/.agents/skills/
```

文件名必须保持 `SKILL.md`。确认装上了：`ls ~/.agents/skills/standard-file-structure/SKILL.md` 能列出这个文件。

#### OpenCode

```bash
git clone https://github.com/SEAMAN9000/standard-file-structure.git
mkdir -p ~/.config/opencode/skills
cp -r standard-file-structure/skills/standard-file-structure ~/.config/opencode/skills/
```

确认装上了：`ls ~/.config/opencode/skills/standard-file-structure/SKILL.md` 能列出这个文件。

## 触发

| 中文 | English |
|---|---|
| /standard-file-structure | /standard-file-structure |
| 建立新项目 / 新建项目 / 开个新项目 | start a new project / new project |
| 创建项目 X | create a project |
| 建个新文件夹 | |
| 这个文件放哪 | where does this file go |
| 按标准结构 | set up the project structure |
| 整理项目结构 | |
| 检查项目结构 | |

不会触发的说法：只问某个文件里写了什么；要设计一个功能；要把项目上传或发给别人。

想强制调用：在 Claude Code 里输入 `/standard-file-structure`；在其他工具里直接说「用 standard-file-structure 这个 skill」。

## 跑完之后

**流程**

1. 新建项目：AI 建好项目文件夹、`PROJECT.md`、`output/` 和 AI 说明文件。不需要确认，几秒钟完成。
2. 日常放文件：AI 在写新文件前先读 `PROJECT.md` 的登记表；新建文件夹时同时登记一行。不需要确认。
3. 整理已有的项目：必须同时满足两个前提才动手，一是用户明确同意，二是另开一次对话专门讨论怎么改、确认方案，不在当前对话里顺手就改。动手前先把整个项目打包备份。

**产物**

Claude Code 新建的项目：

```text
<项目名>/
├─ PROJECT.md
├─ AGENTS.md
├─ CLAUDE.md
└─ output/
```

Codex CLI 和 OpenCode 新建的项目：

```text
<项目名>/
├─ PROJECT.md
├─ AGENTS.md
└─ output/
```

之后按需要出现的文件夹只有五个固定名字：`brief/`（目标）、`plan/`（计划）、`resource/`（外来素材）、`work/`（过程文件）、`log/`（日志），外加可选的 `backup/`（整项目压缩包）。成品按版本放进 `output/v1/`、`output/v2/`。

**改动范围**

- 会改：新建项目时创建上面的文件；之后更新 `PROJECT.md` 的登记表；往已有的 `AGENTS.md`、`CLAUDE.md` 里追加内容时只追加、不覆盖。
- 不会改：文件的内容；其他 skill 和工具规定了位置的文件；已经存在的项目，除非用户明确同意并另开一次对话讨论过方案。

**随时检查**

```bash
python <skill 安装位置>/scripts/structure_guard.py <项目文件夹>
```

它只检查带 `format_version` 标志的项目，只报告、不改任何文件。

**失败时**

- 新建项目中途中断：项目文件夹里可能只有一部分文件。对 AI 再说一次「新建项目」并指明同一个文件夹，它会补上缺的，不覆盖已有的。
- 检查脚本报告有问题：按它列出的位置把文件归位，或在 `PROJECT.md` 里补上登记，再运行一次。
- 整理已有项目中途中断：动手前打的压缩包在该项目的 `backup/` 里，解压即可恢复。

## License

MIT — 详见 [LICENSE](./LICENSE)
