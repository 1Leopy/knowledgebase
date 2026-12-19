---
id: de75a8c6-3d63-41e7-8a95-97497bcc3e5f
---

# How Git Actually Works

**Git is a tool that keeps a full history of your project's files, so you can see every saved version and go back to any of them.**

## Before you start
<!-- bite: 088fcec5-36a1-47d3-a39b-eabf27909d76 -->

You need [[git/05-branching|Branching]] done: `main` plus `add-drinks` and `weekend-hours`, one commit each.

After this lesson you will be able to:

- walk from a commit to its tree to the file inside it, using only hashes;
- find an object and a branch as files in the `.git` folder;
- show that unchanged files are stored once, however many commits and branches use them.

## What Git stores
<!-- bite: 3be83a81-ca64-4d70-8378-178446186eb8 -->

When you save work in other tools, the old version is usually gone. What if every save kept the whole folder exactly as it was at that moment, who changed it and why? That saved folder-at-a-moment is a commit here, and Git stores each file inside it once, under a name made from its contents.

You have been making commits and branches for three lessons. This lesson opens `.git` to see what those commands actually wrote: commits, trees and blobs, plus the small files that point at them. Once that picture is clear, merging, rebasing and undoing stop looking like magic.

## Think of it like this
<!-- bite: a6f54eee-f4e0-4745-869e-c44de1d332bf -->

Think of a library where every book is shelved under a number worked out from its own text, so two identical books always get the same number and only one copy is kept. A catalogue card lists titles against shelf numbers, and a bookmark on the front desk says which card is "today's". Blobs are the books, a tree is the catalogue card, a commit is a dated card that also names the card before it, and a branch is the bookmark.

**Where the analogy stops working.** A library never rewrites its numbering; in Git, changing even one letter of a file gives it a new number, so an old version can never be overwritten, only added to.

## Where we stopped
<!-- bite: 8ec7cb7d-48f5-4658-b749-7b8615858ecd -->

`mama-put-menu` has six commits on `main` and two side branches, `add-drinks` and `weekend-hours`, one commit each. You've added, committed, staged parts of files and branched. Nothing in this lesson changes the repository: it only looks inside.

## Terms used in Git objects and refs
<!-- bite: a676b382-78ae-4f81-9dd9-0c17ede48ca0 -->

1. **Object**: This is also known by its hash, the SHA-1 fingerprint Git makes from its contents. An object is one of the four things Git stores: a blob, a tree, a commit or a tag.
2. **Blob**: The content of a single file, with no filename and nothing else. Two files with identical content share one blob.
3. **Tree**: A directory listing: entries of mode, name and hash pointing at blobs for files and at other trees for subfolders.
4. **Commit**: A snapshot object. It points at a root tree and at its parent commit or parents, and records the author, the committer and the message.
5. **Ref**: A small file holding one commit's hash under a readable name, such as `refs/heads/main`. A branch is a ref.
6. **HEAD**: The name for where you are now. Usually `.git/HEAD` holds `ref: refs/heads/<branch>`; in a detached HEAD it holds a commit hash directly.
7. **Hash**: A short fingerprint made from the contents. Because the hash is made only from the contents, identical contents always get the same name.

## Git is a content-addressable filesystem
<!-- bite: 3f52c9c8-a308-46f7-ade8-b4658d3017c8 -->

Most version control systems track changes (diffs). Git tracks **snapshots** — complete states of every file at every commit. Understanding this explains why Git is so fast and why operations like branching are nearly instantaneous.

Everything Git stores is an **object**, identified by a **SHA-1 hash** of its content. If two files have identical content, they share one object. If a file doesn't change between commits, the new commit just points to the same object — no duplication.

```bash
# See Git's object store
ls .git/objects/

# Inspect any object
git cat-file -t a1b2c3d    # Type: blob, tree, commit, or tag
git cat-file -p a1b2c3d    # Pretty-print the content
```

## The four object types
<!-- bite: ab4f4d5d-bb4b-46ec-b7b5-c50d6cd1dc1b -->

**Blob** — stores the content of a single file. No filename, no metadata. Just bytes.

**Tree** — stores a directory listing: a list of (mode, name, SHA) entries pointing to blobs (files) and other trees (subdirectories).

**Commit** — stores:
- A pointer to a tree (the root of the snapshot)
- A pointer to the parent commit (or multiple parents for merges)
- Author name, email, timestamp
- Committer name, email, timestamp
- The commit message

## The four object types: tag — stores a pointer
<!-- bite: 15d3f85b-4bce-4cdb-bcb1-f680ad1aacef -->

**Tag** — stores a pointer to another object (usually a commit) with a name, message, and optional signature.

```bash
# See what a commit actually contains
git cat-file -p HEAD
# tree 4b825dc642cb6eb9a060e54bf8d69288fbee4904
# parent a1b2c3d4e5f6...
# author Kingsley Ihemelandu <k@example.com> 1746000000 +0000
# committer Kingsley Ihemelandu <k@example.com> 1746000000 +0000
#
# feat: add user authentication

# See what a tree contains
git cat-file -p HEAD^{tree}
# 100644 blob a8c3f... README.md
# 040000 tree 9f7d2... src
# 100755 blob b2e4a... deploy.sh
```

## Seeing a commit, its tree and its blob
<!-- bite: 2a00bfed-2ccb-46dc-a3ec-2202c263cb63 -->

Follow the hashes from the commit to the file inside it:

![A horizontal chain in which HEAD points at the branch ref refs/heads/main, the ref names the Add the menu commit, the commit points at its tree, and the tree lists menu.md pointing at the blob holding the menu bytes with no filename.](images/git-objects.svg)

## Refs — human-readable names for SHAs
<!-- bite: 0ba59424-561a-4070-942c-53b29f3490da -->

Refs are files in `.git/refs/` that store a SHA. They're just pointers to objects.

```bash
cat .git/refs/heads/main          # The SHA of the latest commit on main
cat .git/refs/remotes/origin/main # What origin/main points to
cat .git/HEAD                     # What's currently checked out

# HEAD is special — it points to the current branch ref (or directly to a SHA in detached HEAD)
cat .git/HEAD
# ref: refs/heads/main   ← on a branch
# or
# a1b2c3d4e5f6...        ← detached HEAD
```

## How a commit changes the graph
<!-- bite: 0523cc09-205d-4fb7-8b9e-018fe69e79d2 -->

When you make a commit, Git:
1. Creates blob objects for any changed files
2. Creates tree objects for affected directories
3. Creates a commit object pointing to the root tree and the parent commit
4. Moves the current branch ref to point at the new commit SHA

```text
Before commit:
  main → C2 → C1

After commit:
  main → C3 → C2 → C1
  HEAD → main (still tracking main)
```

## How a commit changes the graph: branching is just creating a
<!-- bite: 4cf7617e-c316-4cff-9dd7-acac01173a3b -->

Branching is just creating a new ref file pointing at a commit. It costs nothing — just 41 bytes.

```bash
# What branch creation actually does
cat .git/refs/heads/main      # a1b2c3d4...
git checkout -b feature       # Creates .git/refs/heads/feature with same SHA
cat .git/refs/heads/feature   # a1b2c3d4... (same SHA, new ref)
```

## The .git directory
<!-- bite: 231b981f-6f67-4d01-9958-2df039c6fd6b -->

```text
.git/
├── HEAD              # Current branch or commit
├── config            # Repo-level config
├── description       # Used by GitWeb (not important)
├── index             # The staging area (binary file)
├── COMMIT_EDITMSG    # Last commit message
├── MERGE_HEAD        # Present during a merge conflict
├── REBASE_HEAD       # Present during a rebase
├── hooks/            # Client-side hook scripts
├── info/             # exclude file (like .gitignore but not tracked)
├── logs/             # Reflog — history of where refs have pointed
│   ├── HEAD
│   └── refs/heads/main
├── objects/          # All objects (blobs, trees, commits, tags)
│   ├── pack/         # Packed objects (efficient storage)
│   └── info/
└── refs/             # Branch, tag, and remote refs
    ├── heads/        # Local branches
    ├── remotes/      # Remote tracking branches
    └── tags/         # Tags
```

## Step 1: walk from the commit to the file
<!-- bite: 3df32784-78b6-418c-966b-48671953ba70 -->

Ask Git what each object is and what's inside it. The quotes stop zsh treating `^` and `{}` as special characters.

```bash
cd ~/git-practice/mama-put-menu
git switch main
git cat-file -t HEAD              # commit
git cat-file -p HEAD              # tree <hash>, parent <hash>, author, committer, message
git cat-file -p 'HEAD^{tree}'     # one line per file: 100644 blob <hash>    menu.md ...
git cat-file -p HEAD:menu.md      # the menu itself
```

Now do it with hashes only. Copy the tree hash from the second command and run `git cat-file -p <tree hash>`. Copy the blob hash of `menu.md` from that and run `git cat-file -p <blob hash>`. That's the commit → tree → blob chain from [The Four Object Types](#the-four-object-types). The `parent` line is the link back to the commit before; follow it with `git cat-file -p <parent hash>` and you are walking the history by hand.

**Done when:** you've printed the menu using only hashes you copied.

## Step 2: find a commit and a branch on disk
<!-- bite: 4476dd9f-17bb-4ce6-bc32-ea6f5ad8a4c4 -->

```bash
git rev-parse HEAD                 # the full hash of main's last commit
ls .git/objects/                   # folders named after the first two characters of hashes
cat .git/HEAD
cat .git/refs/heads/main
cat .git/refs/heads/add-drinks
```

Take the first two characters of the `rev-parse` hash: `.git/objects/` has a folder with that name, and inside it a file named after the rest of the hash. That file is the commit. `.git/HEAD` should say `ref: refs/heads/main`, and `.git/refs/heads/main` should hold the same hash `rev-parse` printed. `add-drinks` is just another small file holding a different hash.

If a folder or a branch file is missing, Git has packed it into one bigger file to save space (`git gc` does this); `git cat-file` still finds it.

**Done when:** you've found main's last commit as a file under `.git/objects/`, and seen that each branch is a file holding one hash.

## Step 3: one copy, however many commits use it
<!-- bite: 066b354b-66d5-47ad-8b14-9e06cfef6b2d -->

```bash
git rev-parse main:README.md add-drinks:README.md weekend-hours:README.md
git rev-parse main:menu.md add-drinks:menu.md
```

The first command should print the same hash twice, then a different one: `add-drinks` didn't touch `README.md`, so both branches point at one blob, while `weekend-hours` added the opening hours and got a new blob. The second command prints two different hashes, because `add-drinks` added the Drinks section to the menu.

**Done when:** you can say why two of the three README hashes match.

## Your repo so far
<!-- bite: c2539a32-e54c-4aec-8d44-239db31ff800 -->

```text
main            6 commits
├── add-drinks      +1  Add drinks
└── weekend-hours   +1  Add weekend opening hours
```

Unchanged from [[git/05-branching|Branching]]: this lesson only looked inside `.git`.

---

## Check your understanding
<!-- bite: 598bef93-33bd-4f04-8a93-8b847b19ff44 -->

Try each one before you open the answer.

1. <!-- q: mcq id="b8d3c2bf" -->
   Which Git object holds the content of a single file, with no filename?

   - [x] Blob
   - [ ] Tree
   - [ ] Commit
   - [ ] Tag

   <details><summary>Answer</summary>

   A blob: just the bytes. The filename lives in the tree that points at the blob, which is why two files with identical content share one blob.

   </details>

2. <!-- q: mcq id="f48548d0" -->
   What does a commit object point to? Choose all that apply.

   - [x] A tree, the root of the snapshot
   - [x] Its parent commit, or two parents for a merge
   - [ ] A list of the lines that changed since the parent
   - [ ] Every branch that contains it

   <details><summary>Answer</summary>

   A tree and its parent or parents, plus author, committer and message. Git stores snapshots, not diffs; a diff is worked out when you ask for one. Branches point at commits, not the other way round.

   </details>

3. <!-- q: mcq id="709a05d4" -->
   A project has 200 files. You edit one of them and commit. What does the new commit's snapshot do with the other 199?

   - [ ] Copies all 199 into new blobs
   - [x] Points at the same blobs the previous commit used
   - [ ] Leaves them out, so only the changed file is in the commit
   - [ ] Stores a diff for each of them

   <details><summary>Answer</summary>

   It reuses the existing blobs. Objects are named by the hash of their content, so unchanged content already has an object. Every commit is still a complete snapshot, with no duplication.

   </details>

4. <!-- q: exact id="2e227f31" answer="ref: refs/heads/feature" accept="refs/heads/feature" -->
   You are on a branch called `feature`. What does `cat .git/HEAD` print?

   <details><summary>Answer</summary>

   `ref: refs/heads/feature`. HEAD normally points at a branch, and the branch points at a commit. In detached HEAD it holds a commit SHA directly instead.

   </details>

5. <!-- q: open id="64e084a1" -->
   Why is creating a branch in Git almost instant, no matter how big the project is?

   <details><summary>Answer</summary>

   A branch is only a ref: a small file in `.git/refs/heads/` holding one commit SHA. Creating one writes that file (about 41 bytes) and copies nothing else. The commits, trees and blobs are already there and are shared.

   </details>

## Before moving on
<!-- bite: e6e48049-2cfe-41d4-bdbf-d8b5ba709352 -->

A commit is a snapshot: it points to a tree, the tree lists the files and points to their blobs, and a branch is a file holding a commit's hash. You've now seen each of those with your own eyes in `mama-put-menu`.

**Next:** [[git/07-merging|Merging]]. You have two finished side branches. Next you bring both into `main`, and then cause a real conflict and fix it.

## Related
<!-- bite: d028184a-1e4a-4844-afe8-1839643e13ff -->

- [[git/03-your-first-commits|Your First Commits]] — the commits this lesson takes apart
- [[git/04-the-three-trees|The Three Trees]] — the model layered on top of the object store
- [[git/08-rebasing|Rebasing]] — why replayed commits get new SHAs makes sense only from here
- [[git/14-undoing-things-2|Undoing Things 2]] — the reflog is just a log of ref movements
- [[git/index|Git course map]]

## About this lesson
<!-- bite: 92dfd1dc-3f98-48f3-9a21-b72fdbe2f887 -->

- **Not run yet:** the steps haven't been run, so the outputs here are what Git should print, not what it printed. Listed in labs/README.md, "Labs not run yet".

**Level:** Beginner → Intermediate. **Covers:** The object model underneath every command: blobs, trees, commits and tags, the refs that name them, and what is actually inside `.git/`. Every later note is easier once this one lands. **Position:** Lesson 6 of 28; it only looks inside the practice repository (`mama-put-menu`) and changes nothing.
