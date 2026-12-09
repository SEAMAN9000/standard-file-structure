# standard-file-structure

> A project directory standard for AI coding assistants: it scaffolds a fixed folder skeleton when a project is created, then gives every file a fixed place and a fixed way to be registered, so you end up with a project where any person or any AI can find things quickly.

📖 中文: [README.md](./README.md)

```bash
npx skills add SEAMAN9000/standard-file-structure -g
```

## When to Use

Three things tend to happen when you build projects with an AI over time: deliverables land in a different place each time and are hard to find later; every project has its own folder logic, so switching projects means relearning; the project root fills up with loose files, and folder names drift (`data`, `reference` and `drafts` all meaning the same kind of thing). This skill defines a very small standard and writes the rules into the project's own instruction file, so the AI places files the same way every time it opens the project.

It handles two things only: which folder a file goes in, and how it is registered so it can be found. It has no say over what the files contain or which tool writes them.

Boundary: this skill only makes sure files can be found; it does not make sure they get read. `brief/`, `plan/` and `log/` are fixed places to keep things, and installing this skill does not make the AI read the goals, plans and logs before each piece of work. If you want that, add a line asking for it to the project's instruction file, or pair this skill with another tool.

✅ A good fit:

- You are creating a project and want a fixed structure from day one.
- You have a file and are not sure which folder it belongs in.
- You want to check that a project's root is clean and its folders are all registered.
- Several AI coding tools will work on the same project and need to follow the same placement rules.

❌ Not a fit:

- You only want to read or edit one file: ask the AI to open that file.
- You want to design a feature, write code or write a document: those belong to their own skills; this skill only decides where the result goes.
- You want to clean a project and send it to someone or upload it to GitHub: that is a release workflow; use a tool built for sanitizing and publishing.
- You want to track progress, phases or to-dos: use a project-management tool; its records simply go under `log/` in this standard.

## What It Looks Like

Below is a record of one real session in Claude Code, translated from Chinese. Lines after "User:" are what the user said; lines after "AI:" are the AI's replies.

```text
User: New project, call it reading-notes. It's for organizing my reading notes.

AI: The project is created with four things in it:

    reading-notes/
    ├─ PROJECT.md   the registry: where each folder is and what it holds
    ├─ AGENTS.md    the file-structure rules for every AI assistant
    ├─ CLAUDE.md    a single line pointing to AGENTS.md
    └─ output/      deliverables go here

    No other folders yet; each one is created when it is first needed.
    Check passed: output/ exists, the root is clean, folders and deliverable
    versions are all registered, and the AI instruction files link to the rules.

User: I downloaded three paper PDFs. Where does this file go?

AI: They come from outside and will not be changed, so they go in resource/.
    That folder did not exist, so I created it, moved the three PDFs in,
    and added a line to the registry in PROJECT.md:

    resource: external material: downloaded paper PDFs (read-only)

    Check passed: output/ exists, the root is clean, folders and deliverable
    versions are all registered, and the AI instruction files link to the rules.
```

The same every time: the things created with a new project (these four in Claude Code; three in Codex CLI and OpenCode, which have no `CLAUDE.md`), the fixed folder names, and registering a folder at the moment it is created. What varies: the project name, the wording in the registry, and which folders get used.

What the user does: say one sentence to create a project; later, ask whenever a file's place is unclear.

## Runtime Support

### ✅ Claude Code

- Install location: `~/.claude/skills/standard-file-structure/` (available in all projects) or `.claude/skills/standard-file-structure/` inside a project.
- Project instruction file: Claude Code reads `CLAUDE.md`. This skill writes the rules into `AGENTS.md` and puts a single line `@AGENTS.md` in `CLAUDE.md` to reference it.
- Trigger: invoked automatically when what you say matches the skill's use cases; you can also type `/standard-file-structure`.
- Optional automatic check: the check script can be set to run at the end of every conversation; the setup is described in the "检查脚本" section of `SKILL.md`.

### ✅ Codex CLI

- Install location: `~/.agents/skills/standard-file-structure/` or `.agents/skills/standard-file-structure/` inside a project.
- Project instruction file: `AGENTS.md`, with the rules written directly in it.
- Trigger: invoked automatically when what you say matches the skill's use cases.
- Run the check script by hand; the command is under "After a Run".

### ✅ OpenCode

- Install location: `~/.config/opencode/skills/standard-file-structure/` or `.agents/skills/standard-file-structure/` inside a project.
- Project instruction file: `AGENTS.md`, with the rules written directly in it.
- Trigger: invoked automatically when what you say matches the skill's use cases.
- Run the check script by hand; the command is under "After a Run".

The three tools differ in two places only: Claude Code gets an extra one-line `CLAUDE.md`, and the end-of-conversation automatic check is provided for Claude Code only. The check script needs Python 3 on the machine.

## Install

### One-line install

```bash
npx skills add SEAMAN9000/standard-file-structure -g
```

Node.js must be installed first. `-g` installs the skill globally, for all projects; this skill is a convention shared by every project, so that is the recommended way. Drop `-g` to install it into the current project only; add `-a <tool>` to install it for specific tools only. The installer detects which AI coding tools are on the machine and installs to each tool's own location.

### Manual install

git must be installed first. The commands below are written for macOS and Linux; on Windows, run them in Git Bash.

#### Claude Code

```bash
git clone https://github.com/SEAMAN9000/standard-file-structure.git
mkdir -p ~/.claude/skills
cp -r standard-file-structure/skills/standard-file-structure ~/.claude/skills/
```

To confirm it is installed: `ls ~/.claude/skills/standard-file-structure/SKILL.md` lists the file; start a new conversation, type `/`, and `standard-file-structure` appears.

#### Codex CLI

```bash
git clone https://github.com/SEAMAN9000/standard-file-structure.git
mkdir -p ~/.agents/skills
cp -r standard-file-structure/skills/standard-file-structure ~/.agents/skills/
```

The file name must stay `SKILL.md`. To confirm it is installed: `ls ~/.agents/skills/standard-file-structure/SKILL.md` lists the file.

#### OpenCode

```bash
git clone https://github.com/SEAMAN9000/standard-file-structure.git
mkdir -p ~/.config/opencode/skills
cp -r standard-file-structure/skills/standard-file-structure ~/.config/opencode/skills/
```

To confirm it is installed: `ls ~/.config/opencode/skills/standard-file-structure/SKILL.md` lists the file.

## Trigger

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

What does not trigger it: asking only what a file says; asking to design a feature; asking to upload a project or send it to someone.

To force it: in Claude Code, type `/standard-file-structure`; in the other tools, say "use the standard-file-structure skill".

## After a Run

**Flow**

1. Creating a project: the AI creates the project folder, `PROJECT.md`, `output/` and the AI instruction files. No confirmation needed; it takes a few seconds.
2. Day-to-day file placement: the AI reads the registry in `PROJECT.md` before writing a new file, and registers a line whenever it creates a folder. No confirmation needed.
3. Reorganizing an existing project: two conditions must both hold before anything is touched. The user has explicitly agreed, and a separate conversation has been opened to discuss the plan and confirm it, so nothing is changed on the spot in the current one. Before touching anything the AI packs the whole project into a backup archive.

**What you get**

A project created by Claude Code:

```text
<project>/
├─ PROJECT.md
├─ AGENTS.md
├─ CLAUDE.md
└─ output/
```

A project created by Codex CLI or OpenCode:

```text
<project>/
├─ PROJECT.md
├─ AGENTS.md
└─ output/
```

Folders that appear later, as needed, have only five fixed names: `brief/` (goals), `plan/` (plans), `resource/` (external material), `work/` (working files), `log/` (logs), plus the optional `backup/` (whole-project archives). Deliverables go by version into `output/v1/`, `output/v2/`.

**Scope of changes**

- Changes: creates the files above for a new project; afterwards updates the registry in `PROJECT.md`; when `AGENTS.md` or `CLAUDE.md` already exist, it appends and never overwrites.
- Does not change: the contents of your files; files whose location is set by another skill or tool; any existing project, unless the user explicitly agrees and the plan has been discussed in a separate conversation.

**Checking at any time**

```bash
python <skill install location>/scripts/structure_guard.py <project folder>
```

It checks only projects that carry the `format_version` marker, and it only reports; it changes no files.

**If something fails**

- Project creation is interrupted: the project folder may hold only some of the files. Tell the AI "new project" again and name the same folder; it fills in what is missing and overwrites nothing.
- The check script reports problems: move the listed files to where they belong, or add the missing lines to `PROJECT.md`, then run it again.
- Reorganizing an existing project is interrupted: the archive made beforehand is in that project's `backup/`; unpack it to restore.

## License

MIT — see [LICENSE](./LICENSE)
