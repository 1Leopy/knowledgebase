---
id: e4c37a1b-9732-450f-af6f-1b9fd4eab157
---

# Power Tools

**Git's power tools are the less common features you reach for in special cases, such as submodules, worktrees and patches.**

## Before you start
<!-- bite: bc50dcc4-077f-473d-a508-bf86880c8cb5 -->

You need [[git/17-the-github-cli|The GitHub CLI (gh)]] done: release `v0.3.0` exists, and issue #1 asks for a Sunday menu. `ada-laptop` from [[git/09-remotes-and-collaboration|Remotes and Collaboration]] is used in Step 3.

After this lesson you will be able to:

- fix something urgent in a second worktree without touching unfinished work;
- copy one commit to another branch with `cherry-pick`;
- send a commit as a patch file and apply it;
- add a repository inside another as a submodule.

## What the power tools are
<!-- bite: 8a60544a-5c96-4317-86ad-bf90d9958c36 -->

Some moments a single folder and a single branch cannot hold at once: unfinished Sunday work in one hand and an urgent price fix in the other, one fix needed on an old release, or a commit that must travel as a file to somebody with no access. Reach-for-occasionally features exist for exactly those shapes of problem, and most days you will not need them.

## Think of it like this
<!-- bite: 447a2a66-47ed-4ace-adec-2807880c1573 -->

Think of the powerful drawer in a toolbox. The everyday screwdriver stays on the bench, and the odd-shaped tools come out only for the awkward bolt — worth knowing where they are and what each one grips.

**Where the analogy stops working.** These tools are not stronger versions of the daily ones; each solves a different shape of problem, and using one where a plain branch or clone fits usually makes life harder.

## Where we stopped
<!-- bite: 70aeda5c-dfa2-4f63-9f45-747ce82fb195 -->

`mama-put-menu` is at `v0.3.0` on GitHub, with issue #1 open: "Add a Sunday menu".

## Terms used in power tools
<!-- bite: 030f484a-37c2-49ca-8c38-67843e3c00bf -->

1. **Worktree**: A linked working folder attached to a repository. It is also known as a **linked worktree**, and it shares the repository's one history with the main folder.
2. **Cherry-pick**: Copying one commit's change onto your current branch as a new commit. Use it to carry a single fix somewhere without merging everything else.
3. **Patch**: A file holding a set of changes, usually written by `git diff` or `git format-patch`. Another copy can apply it with `git apply` or `git am`.
4. **Format-patch and git am**: `git format-patch` writes each commit as a patch file with its author and message. `git am` applies such patches as new commits, keeping the original author.
5. **Submodule**: A Git repository embedded inside another at a pinned commit. This is also known through its `.gitmodules` file, which records where the submodule lives and which commit the parent holds.

## What submodules are
<!-- bite: 5346b5f8-b6e4-40e2-8390-0d16919a652c -->

A submodule is a Git repository embedded inside another Git repository. The parent repo stores a reference to a specific commit in the submodule — not the submodule's files directly. Useful for including shared libraries, common components, or external dependencies you want to pin to a specific version.

**Submodules are complex.** Only use them when you have a genuine need to include one repo inside another and pin it to a specific commit. Many teams use package managers instead.

## What submodules are: adding a submodule
<!-- bite: 0295716a-5515-40b5-959c-b5c5ea8883bb -->

```bash
# Adding a submodule
git submodule add https://github.com/org/lib.git path/to/submodule
git submodule add -b main https://github.com/org/lib.git path/to/lib  # Track a branch

# This creates:
# - A directory at path/to/submodule (the submodule repo)
# - A .gitmodules file with the submodule config
# - A commit-like entry in the parent repo's tree

# Cloning a repo with submodules
git clone --recurse-submodules url
# Or for existing clones:
git submodule init
git submodule update
# Combined:
git submodule update --init --recursive
```

## Working with submodules
<!-- bite: c9d60547-5fc4-4391-a287-2569b71969f2 -->

```bash
# Update all submodules to their recorded commits
git submodule update --recursive

# Update submodules to latest commit on their tracked branch
git submodule update --remote

# Run a command in each submodule
git submodule foreach 'git pull origin main'
git submodule foreach --recursive 'git status'

# Check submodule status
git submodule status

# Change submodule URL
git submodule set-url path/to/sub new-url

# Remove a submodule
git submodule deinit path/to/sub    # Deregister
git rm path/to/sub                  # Remove from index and working tree
rm -rf .git/modules/path/to/sub     # Remove submodule's git data
```

---

## Git worktrees
<!-- bite: 3498d30d-b996-427c-b1cb-f32ff75aae96 -->

A worktree is a linked working directory attached to a repository. Instead of cloning the repo again to work on two branches simultaneously, you create a new worktree — same git history, different branch, different directory.

**Use case:** You're deep in a feature and need to make an urgent hotfix on main. Instead of stashing everything and switching branches, create a worktree for the hotfix.

## Git worktrees: create a worktree for hotfix
<!-- bite: 0820bc21-0cc1-4048-b295-2b3eb74f2700 -->

```bash
# Create a worktree for hotfix on main
git worktree add ../hotfix main         # Create ../hotfix directory on main branch
git worktree add ../hotfix -b hotfix/critical  # Create with new branch

# Work in the new worktree (different terminal/directory)
cd ../hotfix
# Make changes, commit, push

# List worktrees
git worktree list

# Remove a worktree
git worktree remove ../hotfix          # Remove linked worktree
git worktree prune                     # Clean up stale worktree info
```

## Worktrees vs cloning again
<!-- bite: 89222857-68cc-4f2d-8653-b9573885e640 -->

| | Worktree | Clone |
|---|---|---|
| Shared git history | Yes | No (separate .git) |
| Disk usage | Minimal | Full copy |
| Can be on same branch | No | Yes |
| Setup time | Instant | Slow (download) |
| Best for | Quick context switches | Independent experiments |

---

---

## Seeing two worktrees on one repository
<!-- bite: fe981d78-cd3f-4e28-be67-5ec6c2d74a65 -->

The urgent fix, without disturbing the unfinished work:

![One shared repository history at the top with two folder boxes below it, mama-put-menu holding feat/sunday-menu with its Sunday edit still uncommitted, and menu-hotfix holding a clean fix/beans-price branch where the urgent fix is committed.](images/git-worktrees.svg)

## Advanced diff and patch
<!-- bite: 95e18ad3-1982-48d6-bf79-f553c6022b5c -->

```bash
git diff --word-diff            # Word-level diff (good for documentation)
git diff --word-diff=color      # Coloured word diff
git diff --color-words          # Similar to word-diff=color
git diff --ignore-whitespace    # Ignore all whitespace
git diff -b                     # Ignore whitespace changes
git diff -w                     # Ignore all whitespace
git diff --ignore-blank-lines   # Ignore blank line changes
git diff --diff-filter=M        # Only modified files
git diff --diff-filter=A        # Only added files
git diff --diff-filter=D        # Only deleted files
git diff --diff-filter=R        # Only renamed files
git diff --name-only            # Only filenames, no content
git diff --name-status          # Filenames with status (M, A, D, R)
git diff --stat                 # Summary: files changed, insertions, deletions
git diff --compact-summary      # More compact stat
git diff -U10                   # Show 10 lines of context (default is 3)
```

## Creating and applying patches
<!-- bite: 582da4aa-efae-4dd0-97af-913d8b9294a5 -->

```bash
# Create a patch file
git diff > my-changes.patch                    # Working directory changes
git diff HEAD~3 > last-3-commits.patch         # Specific commits
git format-patch HEAD~3                        # 3 separate .patch files, one per commit
git format-patch -1 HEAD                      # Just the latest commit
git format-patch main..feature                # All commits in feature not in main
git format-patch main..feature --stdout > feature.patch  # Single file

# Apply patches
git apply my-changes.patch                    # Apply a diff patch
git apply --check my-changes.patch            # Check if patch applies cleanly
git apply --stat my-changes.patch             # Show what would be applied
git am feature.patch                          # Apply a format-patch patch (preserves author)
git am --abort                                # Abort failed am
git am --continue                             # Continue after resolving conflict
```

## Cherry-pick
<!-- bite: 057108b5-4a15-43ad-bd57-44b3ee9ce912 -->

Cherry-pick applies the changes from a specific commit onto your current branch. Useful for pulling a specific bug fix from one branch to another without merging everything.

```bash
git cherry-pick a1b2c3d                       # Apply commit a1b2c3d
git cherry-pick a1b2c3d b2c3d4e               # Apply two commits
git cherry-pick a1b2c3d..e5f6071              # Apply a range
git cherry-pick -n a1b2c3d                    # Apply without committing (stage only)
git cherry-pick -x a1b2c3d                    # Append "(cherry picked from commit...)" to message
git cherry-pick --edit a1b2c3d                # Edit message before committing
git cherry-pick --abort                       # Abort on conflict
git cherry-pick --continue                    # Continue after resolving conflict
```

## Seeing a cherry-pick and a patch
<!-- bite: faf88a1d-3a46-40d2-bb14-e0262de2ecd2 -->

Copying one fix, and sending one commit as a file:

![Two pairs of boxes, a fix commit on main cherry-picked as a new copy onto release/0.3 branched from v0.3.0, and the file 0001-feat-add-a-Sunday-menu.patch written by format-patch then applied by Ada with git am keeping the same author with Ada as committer.](images/git-cherrypick-patch.svg)

## Step 1: an urgent fix while you're mid-change
<!-- bite: ffb3feb4-262f-4590-be69-b0dca258c374 -->

Start the Sunday menu, and don't commit it:

```bash
git switch -c feat/sunday-menu
printf '\n## Sunday\n\n- Jollof rice and chicken\n' >> menu.md
```

Now beans should be 900, today. Instead of stashing, open a second folder on a new branch:

```bash
git fetch
git worktree add ../menu-hotfix -b fix/beans-price origin/main
cd ../menu-hotfix
```

**Done when:** `git worktree list` shows two folders, and `git status` in `menu-hotfix` is clean.

## Step 1: fix it in the second folder
<!-- bite: 07416480-9fbe-4ede-a206-b4602e49d775 -->

In `~/git-practice/menu-hotfix`, change `beans,800` to `beans,900`, check, commit `fix: beans is 900`, then `git push -u origin HEAD && gh pr create --fill && gh pr checks --watch && gh pr merge --squash`.

```bash
cd ../mama-put-menu
git worktree list
git worktree remove ../menu-hotfix
git status                    # your Sunday edit is still here
```

**Done when:** the fix is merged on GitHub and `git status` still shows `menu.md` modified.

## Step 2: copy the fix to the old release
<!-- bite: 2e6c2560-a436-4886-a313-b0b583c40803 -->

Someone still prints menus from `v0.3.0`. Give that release the fix too:

```bash
git stash
git fetch
git switch -c release/0.3 v0.3.0
git cherry-pick <hash of the squashed beans commit on origin/main>
./check-prices.sh
git tag -a v0.3.1 -m "Beans is 900"
git push -u origin release/0.3 && git push origin v0.3.1
git switch feat/sunday-menu && git stash pop
```

Find the hash with `git log --oneline -3 origin/main`. `cherry-pick` makes a new commit on `release/0.3` with the same change.

**Done when:** `git log --oneline -2 release/0.3` shows the beans fix on top of `v0.3.0`.

## Step 3: send a commit as a file
<!-- bite: e3e61149-69b3-4ccb-ae2b-8832e988256d -->

Commit the Sunday menu (`feat: add a Sunday menu`), then make it a patch:

```bash
git format-patch -1 HEAD -o ~/git-practice/patches
```

Ada has no access to GitHub yet, so she applies the file:

```bash
cd ~/git-practice/ada-laptop
git pull
git am ~/git-practice/patches/0001-feat-add-a-Sunday-menu.patch
git log -1 --format='%an | %cn | %s'
```

It should print your name as author, Ada as committer, and the message. That's how the Linux kernel still takes changes: by email.

**Done when:** Ada's `menu.md` has the Sunday section.

## Step 4: a submodule
<!-- bite: 279877ca-f796-4495-a0c5-f169abaede1c -->

Say recipes live in a repository of their own. Try it on a throwaway branch, because this submodule points at a folder on your disk, which nobody on GitHub could fetch:

```bash
cd ~/git-practice
git init -b main recipes && cd recipes
printf '# Jollof rice\n\nParboil the rice...\n' > jollof.md
git add . && git commit -m "Add jollof recipe"
cd ../mama-put-menu
git switch -c try/submodule
git -c protocol.file.allow=always submodule add ~/git-practice/recipes recipes
git commit -m "chore: add recipes as a submodule"
git submodule status
```

The `-c protocol.file.allow=always` is needed only because this submodule is a folder on your disk; Git blocks that by default for safety. A GitHub URL wouldn't need it.

**Done when:** `git submodule status` shows `recipes` at a hash, and `.gitmodules` exists. Then clear it away: `git switch feat/sunday-menu`, `git branch -D try/submodule`, `rm -rf recipes .git/modules/recipes`.

## Your repo so far
<!-- bite: 258631ba-60de-4f4d-9fa1-6d86b73714d2 -->

```text
mama-put-menu/                 on feat/sunday-menu
├── menu.md                    + Sunday section
├── prices.csv                 beans 900 (from main)
└── ...
```

Also: `release/0.3` with tag `v0.3.1` on GitHub; a patch in `~/git-practice/patches`; Ada has the Sunday menu.

---

## Check your understanding
<!-- bite: ae3749f2-e0d6-4991-b40e-453532ebdbf6 -->

Try each one before you open the answer.

1. <!-- q: mcq id="413f4878" -->
   A bug fix landed on `develop` as commit `a1b2c3d`, and you need exactly that fix on `release/2.0` without bringing anything else from `develop`. What do you use?

   - [ ] `git merge develop`
   - [x] `git cherry-pick a1b2c3d`
   - [ ] `git rebase develop`
   - [ ] `git submodule update`

   <details><summary>Answer</summary>

   Cherry-pick. It applies the changes of that one commit as a new commit on your current branch. Add `-x` to record where it came from in the message.

   </details>

2. <!-- q: mcq id="5da0af28" -->
   You are halfway through a feature and need to fix an urgent bug on `main` without stashing anything. Which tool lets you have both branches checked out at once in two folders, sharing one history?

   - [ ] A second `git clone`
   - [x] `git worktree add ../hotfix main`
   - [ ] `git submodule add`
   - [ ] `git stash branch`

   <details><summary>Answer</summary>

   A worktree. It is a second working folder linked to the same repository, so it is instant and uses almost no extra disk. A fresh clone would also work, but it downloads everything again and has a separate history.

   </details>

3. <!-- q: mcq id="801992a5" -->
   What does a parent repository store for a submodule?

   - [ ] A full copy of the submodule's files
   - [x] A pointer to one specific commit in the submodule
   - [ ] The submodule's latest branch, always updated
   - [ ] Nothing; submodules are separate projects

   <details><summary>Answer</summary>

   One pinned commit. The submodule stays where it is until you update it, for example with `git submodule update --remote` and a new commit in the parent.

   </details>

4. <!-- q: exact id="8feee2ec" answer="git submodule update --init --recursive" -->
   You cloned a repository without `--recurse-submodules`, and the submodule folders are empty. What single command fills them in, including submodules inside submodules?

   <details><summary>Answer</summary>

   `git submodule update --init --recursive`.

   </details>

5. <!-- q: mcq id="c61cd466" -->
   You want to send three commits by email so the receiver can apply them with the original authors and messages kept. Which pair of commands?

   - [ ] `git diff > changes.patch` and `git apply`
   - [x] `git format-patch` and `git am`
   - [ ] `git stash` and `git stash pop`
   - [ ] `git cherry-pick` and `git revert`

   <details><summary>Answer</summary>

   `git format-patch` writes each commit as a patch with its author and message, and `git am` applies them as commits. A plain `git diff` patch carries only the changes, with no commit information.

   </details>

## Before moving on
<!-- bite: 51d4a276-3994-4e1d-b889-7deafad7a499 -->

A worktree is a second working folder on the same repository, `cherry-pick` copies one commit's change onto another branch, a patch carries a commit as a file, and a submodule pins another repository at one commit. You won't need them daily, but when you do, nothing else does the job.

**Next:** [[git/19-hooks-and-signing|Hooks and Signing]]. The price check runs on GitHub, after you've pushed. Next you run it on your own laptop before every commit, and sign the menu's first full release.

## Related
<!-- bite: 98143d97-dec3-473a-b61a-2218b333d0db -->

- [[git/07-rebasing|Rebasing]] — cherry-pick is the same replay machinery, one commit at a time
- [[git/10-investigating-history-1|Investigating History 1]] — the diff options here extend `git diff`
- [[git/01-installing-and-setting-up-git-2|Installing and Setting Up Git 2]] — `clone --recurse-submodules`
- [[git/index|Git course map]]

## About this lesson
<!-- bite: f11f5f5b-6f73-4ebc-b532-3c50c8d926d9 -->

- **Not run yet:** the steps haven't been run, so the outputs here are what Git should print, not what it printed. Listed in labs/README.md, "Labs not run yet".

**Level:** Advanced. **Covers:** Submodules, worktrees, patch files and cherry-pick: the tools you reach for occasionally and want documented when you do. **Position:** Lesson 18 of 19, step 17 of the practice repository. Needs GitHub and `gh` (Steps 1 and 2).
