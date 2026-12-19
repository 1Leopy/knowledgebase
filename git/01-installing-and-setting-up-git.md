---
id: 1bc19400-b9b5-4fe9-9049-75eb61def0bb
---

# Installing and Setting Up Git

**Setting up Git means installing it once and telling it who you are and how you like it to behave, such as your name, your email and your default editor.**

## Before you start
<!-- bite: bb49dd84-f62f-4f4e-8d92-d79bee68b378 -->

Nothing from this course yet. You need a terminal you can type commands into: Terminal on macOS or Linux, or Git Bash on Windows (it comes with Git, in Step 1).

After this lesson you will be able to:

- install Git and check its version;
- set the configuration the rest of this course relies on;
- make the empty repository the course builds on;
- tell which file a setting comes from, and override it for one repository.

## What Git is
<!-- bite: 4f2a8c61-7d3e-4b9a-a5c2-1e8f6d0b9c47 -->

Git is a program that keeps a full history of a project's files. Each time you save with it, it records the whole folder as it was, who changed it and why, so you can look at any earlier version or go back to it.

Why bother? Without it, you end up with `menu-final.md`, `menu-final-2.md` and no idea which one is right. With it, there is one folder and every old version is still there. It is also how teams share work: almost every software job expects you to know it.

## What setting up is
<!-- bite: 87df033a-9254-46fb-a3d6-de3fb5e5095b -->

A save records who made it, so Git needs to know your name and email before it will save anything. Configuration is where those facts live: set once in a file, read on every command, and overridable for a single repository when that project needs different answers.

You install Git once and set it up once, and it uses those answers for every project. This lesson sets the few answers the rest of the course relies on, and shows how to tell which file a setting came from.

## Think of it like this
<!-- bite: 71a64906-2c88-468f-b17f-48040d3ff4cc -->

Think of setting up a new phone. You tell it your name, your accounts and how you like the screen and keyboard to behave, once, and it remembers for every app. A few minutes of settings at the start save you trouble later.

**Where the analogy stops working.** A phone setting usually applies everywhere; Git settings stack in levels, so one repository can disagree with all the others, and the closest setting wins.

## Where we stopped
<!-- bite: d5eaabae-6a0c-4186-a929-56b39a8b6146 -->

This is the first lesson, so there's no project yet. You make it here: **`mama-put-menu`**, a folder that will hold the menu and price list of Mama Put, a small food stall. It's plain text on purpose, so you're learning Git and not a programming language at the same time.

Every lesson after this one does something real to this repository. By lesson 19 it's a public GitHub repository with a protected `main` branch, automatic checks, hooks and a signed release.

## Terms used in setting up Git
<!-- bite: 3d29009f-842a-4e7d-841a-f1e42a72fdad -->

1. **Repository**: A project folder that Git is keeping history for. The history lives in a hidden `.git` folder inside it.
2. **Configuration**: The settings Git reads before it runs, stored in files such as `~/.gitconfig` and each repository's `.git/config`.
3. **System, global and local configuration**: The three levels, closest wins. System is for every user on the machine, global is yours for every repository, and local is this repository only.
4. **Alias**: A shortcut name you give a longer command, such as `lg` for the log line every later lesson uses. Git expands it before running anything.

## Terms used in setting up Git: files and copies
<!-- bite: 2ff43745-41d6-44a5-9be0-f55e50729c6e -->

These last three terms are about the files Git reads and the copies of a repository you can make.

5. **.gitignore**: A file listing filename patterns Git should not track. It hides files such as editor backups and operating-system clutter.
6. **Bare repository**: A repository holding only the contents of a `.git` folder, with no working files beside it. Servers and shared copies are usually bare.
7. **Clone**: A copy made from another repository, with its history brought over and a remote pointing back at the original.

## Installing Git
<!-- bite: 9b3e7d15-2c48-4f6a-8e1d-a07c5b2f3e98 -->

Git is one program, installed the usual way for your system. This course needs **Git 2.35 or newer**.

- **Windows**: download Git for Windows from git-scm.com and run the installer. The default answers are fine, except the screen about the initial branch name: pick `main`. It also installs **Git Bash**, the terminal this course uses on Windows. If you use `winget`, `winget install --id Git.Git -e` does the same.
- **macOS**: run `xcode-select --install`, which installs Apple's Git with the developer tools. If you use Homebrew, `brew install git` gives a newer one.
- **Linux**: `sudo dnf install git` on Fedora, `sudo apt install git` on Ubuntu or Debian.

Any text editor works for this course. VS Code shows Git changes on its own, with no extension needed.

## Config levels
<!-- bite: f8b0c820-caf8-4f6d-ba5d-31f2c9ab2935 -->

Git has three config levels, each overriding the previous:

```bash
git config --system   # /etc/gitconfig — applies to all users on the machine
git config --global   # ~/.gitconfig — applies to all your repos
git config --local    # .git/config — applies to this repo only
```

## Seeing the three config levels
<!-- bite: 845a91f7-41c7-4bea-bddb-1b5560c32c09 -->

Read the stack from the widest level down to this repository:

![Three stacked boxes in order, system for every user on the machine, then global for every repository of yours, then local for this repository only, with the local box marked as the winner.](images/git-config-levels.svg)

## Essential configuration
<!-- bite: c38bde8e-865a-46b3-a74d-d45c484dc056 -->

These are the settings you set once, on your first day: who you are, the first branch's name and your editor.

```bash
# Identity — required for commits
git config --global user.name "Kingsley Ihemelandu"
git config --global user.email "kingsley@example.com"

# Default branch name
git config --global init.defaultBranch main

# Default editor
git config --global core.editor nvim

```

## Essential configuration: pull, tools and line endings
<!-- bite: 7178ad87-55f7-480a-8a05-2cf25b3d2bf8 -->

The rest of the essential settings decide what happens on a pull, which tools open for diffs and merges, and how line endings and passwords are handled.

```bash
# Default merge strategy
git config --global pull.rebase false    # merge on pull (explicit)
git config --global pull.rebase true     # rebase on pull
git config --global pull.ff only         # only fast-forward on pull (safest)

# Diff and merge tools
git config --global merge.tool vimdiff
git config --global diff.tool vimdiff

# Colour output
git config --global color.ui auto

# Credential caching
git config --global credential.helper cache               # Cache for 15 minutes
git config --global credential.helper 'cache --timeout=3600'  # 1 hour

# Line ending handling
git config --global core.autocrlf input    # Linux/Mac: convert CRLF to LF on commit
git config --global core.autocrlf true     # Windows: convert LF to CRLF on checkout

# Aliases (see "Useful Aliases" below)
```

## Useful aliases
<!-- bite: 6dbf11bd-346c-4ea3-9889-8f4a322d7902 -->

```bash
git config --global alias.st status
git config --global alias.co checkout
git config --global alias.br branch
git config --global alias.ci commit
git config --global alias.lg "log --oneline --graph --decorate --all"
git config --global alias.unstage "reset HEAD --"
git config --global alias.last "log -1 HEAD"
git config --global alias.visual "!gitk"
git config --global alias.aliases "config --get-regexp alias"
git config --global alias.amend "commit --amend --no-edit"
git config --global alias.pushf "push --force-with-lease"  # Safe force push

# View all config
git config --list
git config --list --show-origin  # Show which file each setting comes from

# View specific setting
git config user.email
git config --global core.editor
```

## The ~/.gitconfig file
<!-- bite: c6bb5e66-48da-41c1-8ab5-ebd1edf83a4f -->

Every `git config --global` command writes a line into one file, `~/.gitconfig`, in your home folder. Here is a full one, in three parts, starting with who you are and the basics.

```ini
[user]
	name = Kingsley Ihemelandu
	email = kingsley@example.com
	signingkey = YOUR_GPG_KEY_ID

[core]
	editor = nvim
	autocrlf = input
	excludesfile = ~/.gitignore_global

[init]
	defaultBranch = main

[pull]
	rebase = false

[push]
	default = current           # Push to same-name branch on remote
	autoSetupRemote = true      # Auto set upstream on first push
```

## The ~/.gitconfig file: signing, rebase, merge and diff
<!-- bite: 91ee511b-9826-4490-8abc-7b8c965a443b -->

The file carries on with the settings for signing, rebasing, merging and diffs.

```ini

[commit]
	gpgsign = true              # Sign all commits

[tag]
	gpgsign = true              # Sign all tags

[rebase]
	autoStash = true            # Auto stash/unstash during rebase
	autoSquash = true           # Auto apply fixup! and squash! commits

[merge]
	conflictstyle = diff3       # Show base in conflict markers (very useful)
	tool = vimdiff

[diff]
	algorithm = histogram       # Better diff algorithm than default myers
	colorMoved = zebra          # Colour moved lines differently from added/removed
```

## The ~/.gitconfig file: aliases, colour and credentials
<!-- bite: 2813527d-e88f-4035-b5cf-3e41dedd4e49 -->

The file ends with the aliases, colour and how long Git remembers your password.

```ini

[alias]
	st = status
	co = checkout
	br = branch -vv
	ci = commit
	lg = log --oneline --graph --decorate --all
	lgs = log --oneline --graph --decorate
	unstage = reset HEAD --
	last = log -1 HEAD --stat
	amend = commit --amend --no-edit
	pushf = push --force-with-lease
	aliases = config --get-regexp alias
	wip = "!git add -A && git commit -m 'WIP'"
	undo = reset HEAD~1 --mixed
	stash-all = stash save --include-untracked

[color]
	ui = auto

[credential]
	helper = cache --timeout=3600
```

## Global .gitignore
<!-- bite: ade20a6c-cf1b-4d6a-b356-c2e25bdfbdb5 -->

```bash
git config --global core.excludesfile ~/.gitignore_global
```

```text
# ~/.gitignore_global — ignored in all repos
.DS_Store
.DS_Store?
._*
.Spotlight-V100
.Trashes
Thumbs.db
*.swp
*.swo
*~
.idea/
.vscode/
*.log
```

---

## Repository setup and cloning
<!-- bite: b7c21859-03e7-46bf-8670-2fb0b9822779 -->

A repository starts one of two ways: you make a new one with `git init`, or you copy one that exists with `git clone`.

```bash
# Initialise
git init                           # Initialise in current directory
git init project-name              # Create directory and initialise
git init --bare repo.git           # Bare repo — no working tree (for servers)

# Clone
git clone url                      # Clone into directory named from URL
git clone url directory-name       # Clone into specific directory
git clone --depth 1 url            # Shallow clone — only latest commit (fast)
git clone --branch feature url     # Clone specific branch
git clone --single-branch url      # Only clone current branch (not all branches)
git clone --recurse-submodules url # Clone with all submodules
git clone --mirror url             # Mirror clone — for backups (bare + all refs)
```

## Adding remotes
<!-- bite: 5150ed0a-e09b-47f0-bea5-91617814dbc2 -->

Once a repository exists, these commands connect it to copies elsewhere, such as the one on GitHub.

```bash
git remote add origin url          # Add remote named origin
git remote add upstream url        # Add upstream (for forks)
git remote -v                      # List remotes with URLs
git remote show origin             # Detailed remote info
git remote rename origin old-name  # Rename remote
git remote remove origin           # Remove remote
git remote set-url origin new-url  # Change remote URL
```

## Step 1: install Git and tell it who you are
<!-- bite: 9ce4c382-fb84-43b8-a10d-f3fce442017a -->

Install Git the way [Installing Git](#installing-git) shows for your system, then check it:

```bash
git --version
```

This should print a line beginning `git version`, such as `git version 2.47.1`. If it says `command not found`, the install didn't finish: close the terminal, open a new one and try again.

Every commit records who made it, so Git won't commit until it knows your name and email:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

**Done when:** `git --version` shows 2.35 or newer, and `git config user.name` prints your name.

## Step 2: the settings this course relies on
<!-- bite: 2449e7e2-e674-4980-86c6-97bd21e424a0 -->

```bash
git config --global init.defaultBranch main
git config --global merge.conflictstyle zdiff3
git config --global core.editor "nano"
git config --global alias.lg "log --oneline --graph --decorate --all"
git config --global alias.st status
```

`zdiff3` shows the original lines inside a conflict, which you'll want when you meet your first conflict in lesson 06; it needs Git 2.35 or newer, so use `diff3` on an older one. For the editor, put whichever you're happy in: `"nano"`, `"vim"`, or `"code --wait"` for VS Code.

**Done when:** `git config --global --get merge.conflictstyle` prints `zdiff3`, and `git config --global --get alias.lg` prints the log line.

## Step 3: make the project's repository
<!-- bite: 6d81c3a2-5e94-4b7f-9c0a-3f2b8e1d7a56 -->

```bash
mkdir -p ~/git-practice/mama-put-menu
cd ~/git-practice/mama-put-menu
git init
git status
```

`git init` should print `Initialized empty Git repository in …/mama-put-menu/.git/`. `git status` should say `On branch main` and `No commits yet`: the branch is `main` because of the setting from Step 2.

**Done when:** `git status` in `~/git-practice/mama-put-menu` says `No commits yet`.

## Step 4: see where a setting lives, then override it
<!-- bite: 2227627e-9a50-40a6-a2d8-193c71bcf9a0 -->

```bash
cd ~/git-practice/mama-put-menu
git config --show-origin user.email         # file:/home/you/.gitconfig ...
git config user.email "menu@mamaput.example"
git config --show-origin user.email         # file:.git/config ...
git config --unset user.email
git config --show-origin user.email         # back to ~/.gitconfig
```

The setting without `--global` goes into this repository's `.git/config` and wins over the global one, only here. That's how you'd use a work email in work repositories and a personal one everywhere else.

**Done when:** you've seen the local value win, and then removed it.

## Your repo so far
<!-- bite: e833262f-0c78-438b-b44e-1177793e6e29 -->

```text
~/git-practice/
└── mama-put-menu/
    └── .git/          NEW: an empty repository
```

No commits yet. Your `~/.gitconfig` has your name and email, the default branch, editor, `zdiff3` and the `lg` and `st` aliases.

---

## Check your understanding
<!-- bite: 8e47f291-ed84-4462-91c1-ce812036f4c4 -->

Try each one before you open the answer.

1. <!-- q: mcq id="07b8fd2f" -->
   Your `~/.gitconfig` sets `user.email` to your personal address, and one work repo's `.git/config` sets it to your work address. Which email do commits in that work repo use?

   - [ ] The personal one, because global applies everywhere
   - [x] The work one, because the repo-level setting overrides the global one
   - [ ] Git refuses to commit until you remove one
   - [ ] Both, one per commit

   <details><summary>Answer</summary>

   The work one. The levels are system, then global, then local, and each one overrides the one before. `git config --list --show-origin` shows which file each value came from.

   </details>

2. <!-- q: gap id="61391502" answers="global;local" -->
   `git config --___` writes to `~/.gitconfig` and applies to all your repos. `git config --___` writes to `.git/config` and applies to this repo only.

   <details><summary>Answer</summary>

   Global, then local. `--system` is the third level, in `/etc/gitconfig`, for every user on the machine.

   </details>

3. <!-- q: exact id="8cdbd877" answer="git clone --depth 1" accept="git clone --depth=1" -->
   You want only the latest commit of a huge repository, not its whole history. What command (without the URL) makes that kind of clone?

   <details><summary>Answer</summary>

   `git clone --depth 1 <url>`, a shallow clone. It is much faster, but you don't have the older history locally.

   </details>

4. <!-- q: mcq id="25b70c8b" -->
   Which config setting shows the original "base" version inside conflict markers, so you can see what both sides changed from?

   - [ ] `diff.algorithm = histogram`
   - [x] `merge.conflictstyle = diff3`
   - [ ] `pull.ff = only`
   - [ ] `rebase.autoStash = true`

   <details><summary>Answer</summary>

   `merge.conflictstyle = diff3`. It adds a `||||||| base` section between your side and theirs, which makes it much easier to understand what each side changed.

   </details>

5. <!-- q: open id="5bdce47a" -->
   Why put `.DS_Store`, `*.swp` and `.idea/` in a global gitignore instead of in each project's `.gitignore`?

   <details><summary>Answer</summary>

   Those files come from your own machine, operating system and editor, not from the project. A global ignore file (`core.excludesfile`) keeps them out of every repo you touch, without filling each project's `.gitignore` with rules about one person's tools.

   </details>

6. <!-- q: mcq id="c4e19a73" -->
   On a new laptop, `git --version` prints `git version 2.34.1`. Which setting from this lesson's Step 2 should you change?

   - [ ] `init.defaultBranch main`, because 2.34 has no default branch setting
   - [x] `merge.conflictstyle zdiff3`, to `diff3`
   - [ ] `alias.lg`, because aliases need 2.35
   - [ ] None of them; every setting works on 2.34

   <details><summary>Answer</summary>

   `merge.conflictstyle`. `zdiff3` arrived in Git 2.35, so on 2.34 use `diff3`, which shows the same base lines a little less tidily. Or install a newer Git.

   </details>

## Before moving on
<!-- bite: b7e66fb4-b34b-4d5b-84de-d10eeff83518 -->

Git is installed once and set up once. Settings live at three levels, and the closest one wins: the repository's `.git/config` beats your `~/.gitconfig`, which beats the system file. `--show-origin` tells you which file a value came from.

**Next:** [[git/02-your-first-commits|Your First Commits]]. `mama-put-menu` is an empty repository. Next you save the menu into it and read the history back.

## Related
<!-- bite: 576888d4-3a3c-4ae1-89b3-cc809df75257 -->

- [[git/02-your-first-commits|Your First Commits]] — the first things saved into this repository
- [[git/19-hooks-and-signing|Hooks and Signing]] — what `commit.gpgsign` and `tag.gpgsign` above actually turn on
- [[devops/01-linux/10-environment-variables|Environment Variables]] — how the shell finds your editor and credentials
- [[git/index|Git course map]]

## About this lesson
<!-- bite: 1150fa7e-5487-4a3d-a6a9-dfd9fd006d20 -->

- **Not run yet:** the steps haven't been run, so the outputs here are what Git should print, not what it printed. Listed in labs/README.md, "Labs not run yet".

**Level:** Beginner. **Covers:** Installing Git on Windows, macOS and Linux, the three config levels, the `~/.gitconfig` worth copying, a global `.gitignore`, and the full set of `init` / `clone` / `remote` options. **Position:** Lesson 1 of 19, step 1 of the practice repository (`mama-put-menu`).
