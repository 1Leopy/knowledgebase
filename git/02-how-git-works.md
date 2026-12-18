---
id: de75a8c6-3d63-41e7-8a95-97497bcc3e5f
---

# How Git Actually Works

**Git is a tool that keeps a full history of your project's files, so you can see every saved version and go back to any of them.**

## Before you start
<!-- bite: 088fcec5-36a1-47d3-a39b-eabf27909d76 -->

You need [[git/01-installing-and-setting-up-git|Installing and Setting Up Git]] done: Git 2.35 or newer knows your name and email, and `~/git-practice/mama-put-menu` is an empty repository.

After this lesson you will be able to:

- make your first commit;
- walk from a commit to its tree to the file inside it, using only hashes;
- find those three objects in the `.git` folder;
- keep files out of a repository with `.gitignore`.

## What Git stores
<!-- bite: 3be83a81-ca64-4d70-8378-178446186eb8 -->

When you save work in other tools, the old version is usually gone. What if every save kept the whole folder exactly as it was at that moment, who changed it and why? That saved folder-at-a-moment is a commit here, and Git stores each file inside it once, under a name made from its contents.

The stored pieces are commits, trees and blobs, plus the small files that point at them. Once that picture is clear, branching, merging and undoing stop looking like magic.

## Think of it like this
<!-- bite: a6f54eee-f4e0-4745-869e-c44de1d332bf -->

Think of a dated photo album of one folder on a shelf. Every save takes a fresh photograph of the whole folder, labels it with who changed what and why, and shelves it in order. To see an earlier state you open the earlier photograph, and two files with identical contents share one photograph of their contents.

**Where the analogy stops working.** Photographs store whole pictures; Git stores each distinct file content once and rebuilds every snapshot from shared pieces, so unchanged files cost nothing extra to keep.

## Where we stopped
<!-- bite: 8ec7cb7d-48f5-4658-b749-7b8615858ecd -->

`mama-put-menu` is an empty repository: Git is set up, the `.git` folder exists, and nothing is saved yet. This lesson makes its first commits and looks at what they put in `.git`.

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

## Step 1: the first commit
<!-- bite: 1c7111e8-c248-4ae2-8527-cc4a2847ce0d -->

```bash
cd ~/git-practice/mama-put-menu
printf '# Mama Put menu\n\n- Jollof rice\n- Fried rice\n- Plantain\n' > menu.md
git add menu.md
git commit -m "Add the menu"
```

You should see `[main (root-commit) 3f9a2c1] Add the menu` and `1 file changed, 5 insertions(+)`. Your seven characters will be different, because the hash depends on your name, email and the time.

**Done when:** `git log --oneline` shows one commit.

## Step 2: walk from the commit to the file
<!-- bite: 3df32784-78b6-418c-966b-48671953ba70 -->

Ask Git what each object is and what's inside it. The quotes stop zsh treating `^` and `{}` as special characters.

```bash
git cat-file -t HEAD              # commit
git cat-file -p HEAD              # tree <hash>, author, committer, message
git cat-file -p 'HEAD^{tree}'     # 100644 blob <hash>    menu.md
git cat-file -p HEAD:menu.md      # the menu itself
```

Now do it with hashes only. Copy the tree hash from the second command and run `git cat-file -p <tree hash>`. Copy the blob hash from that and run `git cat-file -p <blob hash>`. That's the commit → tree → blob chain from [The Four Object Types](#the-four-object-types).

**Done when:** you've printed the menu using only hashes you copied.

## Step 3: find the objects on disk
<!-- bite: 4476dd9f-17bb-4ce6-bc32-ea6f5ad8a4c4 -->

```bash
find .git/objects -type f
cat .git/HEAD
cat .git/refs/heads/main
```

The first command should list three files: the commit, the tree and the blob. Each sits in a folder named after the first two characters of its hash, and the file name is the rest. `.git/HEAD` should say `ref: refs/heads/main`, and `.git/refs/heads/main` should hold the commit's full hash.

**Done when:** you can match each of the three files to the commit, tree and blob hashes from Step 2.

## Step 4: a second commit, with a README and a .gitignore
<!-- bite: b23e3607-f67d-4c3f-92dc-96d67fee378d -->

```bash
printf '# Mama Put menu\n\nThe menu and prices for Mama Put, kept in Git.\n' > README.md
printf '*.tmp\n.DS_Store\n' > .gitignore
touch notes.tmp
git status
```

`git status` should list `README.md` and `.gitignore` as untracked, and say nothing about `notes.tmp`: the `.gitignore` hides it.

```bash
git add README.md .gitignore
git commit -m "Add README and .gitignore"
git cat-file -p HEAD
```

This time the commit has a `parent` line holding the hash of "Add the menu". That line is the link that turns separate snapshots into a history.

**Done when:** `git status` says `nothing to commit, working tree clean`, even though `notes.tmp` is still in the folder, and `git lg` shows two commits.

## Your repo so far
<!-- bite: c2539a32-e54c-4aec-8d44-239db31ff800 -->

```text
~/git-practice/
└── mama-put-menu/
    ├── .git/
    ├── .gitignore     NEW: hides *.tmp and .DS_Store
    ├── menu.md        NEW
    ├── notes.tmp      ignored
    └── README.md      NEW
```

Two commits on `main`: "Add the menu", then "Add README and .gitignore".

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

**Next:** [[git/03-the-three-trees|The Three Trees]]. You've run `git add` and `git commit` twice without looking at what happens between them. Next: the three places a file lives, and how to commit only part of what you changed.

## Related
<!-- bite: d028184a-1e4a-4844-afe8-1839643e13ff -->

- [[git/01-installing-and-setting-up-git|Installing and Setting Up Git]] — where the name and email inside every commit come from
- [[git/03-the-three-trees|The Three Trees]] — the model layered on top of the object store
- [[git/06-rebasing|Rebasing]] — why replayed commits get new SHAs makes sense only from here
- [[git/10-undoing-things|Undoing Things]] — the reflog is just a log of ref movements
- [[git/index|Git course map]]

## About this lesson
<!-- bite: 92dfd1dc-3f98-48f3-9a21-b72fdbe2f887 -->

- **Not run yet:** the steps haven't been run, so the outputs here are what Git should print, not what it printed. Listed in labs/README.md, "Labs not run yet".

**Level:** Beginner → Intermediate. **Covers:** The object model underneath every command: blobs, trees, commits and tags, the refs that name them, what is actually inside `.git/`, and keeping files out with `.gitignore`. Every later note is easier once this one lands. **Position:** Lesson 2 of 17, step 2 of the practice repository (`mama-put-menu`).
