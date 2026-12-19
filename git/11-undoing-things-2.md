---
id: b51c8587-9eec-4e7b-ac68-da8963a8966c
---

# Undoing Things 2: The Reflog, Stashing and Recovery

**The reflog is the record Git keeps on your machine of every place HEAD and each branch has pointed, which is how a commit with no branch on it can be found again.**

## Before you start
<!-- bite: 6bcacabd-a6c9-4f7c-84e6-90b51592ab27 -->

You need [[git/11-undoing-things-1|Undoing Things 1]] done: the `drill` folder from its Step 1, with `add-egusi` holding the commit you moved.

After this lesson you will be able to recover, in under a minute each, from:

- a `reset --hard` too far, and a deleted branch;
- a dropped stash and a rebase that lost a commit;
- a force-push over someone else's work.

## What the reflog is
<!-- bite: 12cceca4-5686-4697-b5a4-f965fcaf4a1d -->

Part 1 moved `main` back on purpose, and the commit was safe because you put a branch on it first. But what about the times you don't: a `reset --hard` too far, a branch deleted, a stash dropped? Is that work gone?

Almost never. Git keeps a private record of every place HEAD and your branches have pointed, and a commit with no branch on it still exists for weeks. This lesson reads that record, the reflog, along with `ORIG_HEAD` and stashes, then drills five recoveries in the same throwaway copy.

## Think of it like this
<!-- bite: 71c39b1f-6479-4982-aca7-2ec68078e178 -->

Think of the call log on your phone. You deleted a contact, but the number you rang last Tuesday is still in the log, with the time you called. Find the right line and you can save the contact again.

**Where the analogy stops working.** A call log keeps only calls; the reflog keeps every move of every branch. And it lives only on your machine: a teammate can't read yours, and yours can't help with work only they had.

## Where we stopped
<!-- bite: 2a9ee7d4-0574-4ce1-ae6c-a47ac5f66acc -->

`mama-put-menu` is untouched. In `~/git-practice/drill/you`, `main` is in step with `origin/main`, and `add-egusi` holds the egusi commit from part 1. Every disaster in this lesson happens here.

## Terms used in recovering
<!-- bite: 714eead1-3c78-4fe2-bb3e-7984c63b4508 -->

1. **Reflog**: The reflog is also known as the **reference log**. It records every time HEAD or a branch ref moved, and it lives only on your machine.
2. **Stash**: A saved set of uncommitted changes, kept by Git under `refs/stash` until you apply or drop it.
3. **ORIG_HEAD**: A saved pointer to where HEAD was before a merge or rebase. It names the state to return to.

## Recovering lost commits
<!-- bite: 3a61359e-dc9b-4682-9b01-3601fca14cf7 -->

If you did `git reset --hard` and lost commits, or if you deleted a branch — the commits aren't gone immediately. Their reflog entries are kept for 30 days by default (`gc.reflogExpireUnreachable`), and entries for commits still on a branch for 90 days (`gc.reflogExpire`). The reflog, next, is how you find them.

## The reflog — your safety net
<!-- bite: 7dd4ebcc-4cdc-48e8-8026-fb868c271f5e -->

The reflog (reference log) records every time HEAD or a branch ref moves — commits, checkouts, resets, rebases, merges. It's local only (not pushed to remotes) and is the single most important tool for recovering from mistakes.

```bash
git reflog                     # Show reflog for HEAD
git reflog show main           # Reflog for main branch
git reflog show --all          # All reflogs
git reflog expire              # Normally runs automatically; cleans old entries

# Reflog output:
# a1b2c3d HEAD@{0}: commit: feat: add login
# b2c3d4e HEAD@{1}: rebase: fast-forward
# c3d4e5f HEAD@{2}: checkout: moving from main to feature
# d4e5f60 HEAD@{3}: reset: moving to HEAD~1
```

## Recovering with reflog
<!-- bite: 2acdc1e3-ae37-410b-9ced-306bfadb6d78 -->

```bash
# Scenario: you did git reset --hard and lost commits
git reflog                     # Find the SHA of the lost commit
git reset --hard a1b2c3d       # Reset to it
# Or: create a branch at that point
git branch recovered-work a1b2c3d

# Scenario: you deleted a branch
git reflog                     # Find the last commit SHA that was on the branch
git checkout -b recovered-branch a1b2c3d

# Scenario: rebase went wrong
git reflog                     # Find the SHA before the rebase started
git reset --hard HEAD@{5}      # Go back to before the rebase

# Scenario: merge was a mistake
git reflog
git reset --hard ORIG_HEAD     # Git saves the pre-merge position in ORIG_HEAD
```

## Finding a lost commit's SHA
<!-- bite: 6988f477-3dae-49ff-b976-5ae4cacd8d1f -->

```bash
git fsck --lost-found          # Find all unreachable objects
ls .git/lost-found/commit/     # SHA files for each lost commit
git show sha                   # Inspect each one
git cat-file -p sha            # See commit details
```

## Seeing a reflog recovery
<!-- bite: 23625015-1851-4466-881e-778a6c892e04 -->

The Step 1 recovery, as a before and after:

![A lost tip named by the reflog entry HEAD at 1 from before the reset, a reset hard HEAD~2 that makes the log show two fewer commits, and a reset hard back to that entry bringing the lost commits back.](images/git-reflog-recovery.svg)

## Stashing
<!-- bite: c1454cef-3db8-4949-8939-ef95ba9b7b92 -->

```bash
git stash                      # Stash tracked modifications and staged changes
git stash push -m "message"    # Stash with a description
git stash -u                   # Also stash untracked files
git stash -a                   # Also stash ignored files
git stash list                 # List all stashes
git stash show                 # Show summary of latest stash
git stash show -p              # Show diff of latest stash
git stash show stash@{2}       # Show specific stash

git stash pop                  # Apply latest stash and delete it
git stash apply                # Apply latest stash but keep it
git stash apply stash@{2}      # Apply specific stash
git stash drop                 # Delete latest stash
git stash drop stash@{2}       # Delete specific stash
git stash clear                # Delete all stashes

# Create a branch from a stash
git stash branch feature stash@{1}   # Create branch, apply stash, drop stash
```

## Partial stashing
<!-- bite: 4372f072-fc87-4868-9afc-36a468a50f15 -->

```bash
git stash -p                   # Interactively stash specific hunks (like git add -p)
git stash push -- file.txt     # Stash only a specific file
git stash push path/to/dir/    # Stash only a directory
```

## When to stash vs when to commit
<!-- bite: 513446dd-c294-4997-bc99-88cb9b92aa2e -->

```text
Use stash when:
- You need to switch context quickly and changes aren't ready to commit
- You want to test something on a clean working directory
- You need to pull but have uncommitted changes

Use a WIP commit instead when:
- Changes will be gone for more than a few hours
- You're switching machines
- Stash history gets complicated

WIP commit approach:
git add -A && git commit -m "WIP: [description]"
# Later: git reset HEAD~1 to un-commit
```

## Step 1: reset --hard too far
<!-- bite: 2c059693-ff6c-41ab-a9a7-9946c9216bec -->

**Cause it:**

```bash
git switch main
git reset --hard HEAD~2       # two pushed commits gone from main
git log --oneline             # only two commits left
```

**Recover:** the reflog remembers where `HEAD` was before.

```bash
git reflog                    # HEAD@{1}: the commit before the reset
git reset --hard HEAD@{1}
```

**Done when:** `git log --oneline -1` matches `git log --oneline -1 origin/main`.

## Step 2: deleted a branch
<!-- bite: 3de78ea9-1eff-4c37-9c7e-eaaece4ee93c -->

**Cause it:**

```bash
git branch -D add-drinks      # Deleted branch add-drinks (was 1a2b3c4).
```

`-D` deletes even though the branch was never merged. Its two commits now have no name.

**Recover:** use the hash Git just printed.

```bash
git branch add-drinks 1a2b3c4
```

If that line has scrolled away, `git reflog` still lists the commits you made on the branch, such as `commit: Add chapman` with its hash at the start of the line — use that hash instead.

**Done when:** `git log --oneline main..add-drinks` shows "Add zobo" and "Add chapman".

## Step 3: dropped a stash
<!-- bite: ff7f411b-55f3-4c78-be87-3fc03c9dc92c -->

**Cause it:** add `- Moi moi` to `menu.md`, then:

```bash
git stash
git stash drop                # Dropped refs/stash@{0} (9f8e7d6...)
```

**Recover:** the stash is a commit, and the hash was in that message.

```bash
git stash apply 9f8e7d6
```

If you lost the message, `git fsck --no-reflog | grep commit` lists unreachable commits; a stash shows up as one of them.

**Done when:** `git diff` shows the moi moi line again. Then `git restore menu.md`.

## Step 4: a rebase that lost a commit
<!-- bite: 3a5e98eb-d6ff-48f3-ae69-79ea642e7feb -->

**Cause it:**

```bash
git switch add-drinks
git rebase -i main
```

In the todo list, delete the `pick ... Add chapman` line, save. The rebase succeeds, and chapman is gone.

**Recover:** before a rebase, Git saves where the branch was as `ORIG_HEAD`.

```bash
git reset --hard ORIG_HEAD
```

`git reflog add-drinks` would also show the old tip, as `add-drinks@{1}`.

**Done when:** `git log --oneline main..add-drinks` shows both commits again.

## Step 5: force-pushed over Ada
<!-- bite: 3eee9d73-eb20-4ee1-98bb-d73d67098d68 -->

**Cause it:** Ada pushes, then you force-push without fetching.

```bash
cd ../ada && printf -- '- Suya\n' >> menu.md && git commit -am "Add suya" && git push
cd ../you && git switch main
printf 'Open 10am to 8pm.\n' >> menu.md && git commit -am "Add hours"
git push --force              # Ada's "Add suya" is gone from the remote
```

**Recover:** Ada still has her commit. In `../ada`: `git fetch`, `git rebase origin/main` — expect a conflict in `menu.md`, because both commits appended a different line at the end of the file. Keep both lines (your `Open 10am to 8pm.` and her `- Suya`), delete the conflict markers, then `git add menu.md`, `git rebase --continue` and `git push`. Then in `you`: `git pull`.

**Prevent:** make another commit in `ada` and push it, commit in `you`, and try `git push --force-with-lease`. It should refuse with `stale info`, because the remote moved since you last fetched.

**Done when:** `git log --oneline origin/main` in `you` has both "Add suya" and "Add hours", and you've seen `--force-with-lease` refuse.

## Your repo so far
<!-- bite: 34b54f77-daef-426e-916e-b1bd89ef847a -->

No change to `mama-put-menu`. In `~/git-practice/drill`, you broke and recovered six things across both parts. Delete it, run `make-drill.sh` again next week, and time yourself: the goal is under a minute each.

---

## Check your understanding
<!-- bite: 337d6eaf-8f12-43fb-8b7c-86584834b260 -->

Try each one before you open the answer.

1. <!-- q: mcq id="628d99d4" -->
   You ran `git reset --hard HEAD~3` and lost three commits you needed. What is the first thing to look at?

   - [ ] `git log`
   - [x] `git reflog`
   - [ ] `git stash list`
   - [ ] Nothing; they are gone for good

   <details><summary>Answer</summary>

   The reflog. It records every move of HEAD, including where it was before the reset. Find that SHA and run `git reset --hard <sha>` or `git branch recovered <sha>`. Unreachable commits stay recoverable for weeks before garbage collection.

   </details>

2. <!-- q: mcq id="74da0d61" -->
   What is the difference between `git stash pop` and `git stash apply`?

   - [ ] `pop` applies all stashes, `apply` only the newest
   - [x] `pop` applies the newest stash and deletes it; `apply` applies it and keeps it
   - [ ] `apply` also stashes untracked files
   - [ ] There is no difference

   <details><summary>Answer</summary>

   `pop` = apply then drop. `apply` keeps the stash in the list, which is handy if you want to apply it to more than one branch.

   </details>

3. <!-- q: open id="6097aced" -->
   Your changes need to wait for two days while you work on something urgent on another branch. Why does the lesson suggest a WIP commit instead of a stash here?

   <details><summary>Answer</summary>

   Stashes are easy to lose track of over days: the list grows, the names are vague, and they live only on this machine. A WIP commit sits on its own branch where you'll find it, and you can push it. When you come back, `git reset HEAD~1` turns it back into uncommitted changes.

   </details>

4. <!-- q: mcq id="e07b4d93" -->
   You rebased `add-drinks` and a commit disappeared from it. Which name points at where the branch was just before the rebase?

   - [ ] `HEAD~1`
   - [x] `ORIG_HEAD`
   - [ ] `origin/add-drinks`
   - [ ] `refs/stash`

   <details><summary>Answer</summary>

   `ORIG_HEAD`. Git saves it before a rebase or merge, so `git reset --hard ORIG_HEAD` puts the branch back. `git reflog add-drinks` shows the same old tip as `add-drinks@{1}`.

   </details>

## Before moving on
<!-- bite: b61db532-559c-467e-983c-b1fab1fc587e -->

Almost nothing in Git is lost straight away: a commit with no branch still exists, and the reflog, `ORIG_HEAD` and the hashes Git prints lead back to it. The one real loss is someone else's pushed work, which is why `--force-with-lease` exists.

**Next:** [[git/12-tags-and-versioning-1|Tags and Versioning 1]]. You can now get back to any commit. Next you give the important ones permanent names: the menu's first release, `v0.1.0`.

## Related
<!-- bite: 9aa2f9ec-0cdf-4b08-a4dd-84b080cace0b -->

- [[git/11-undoing-things-1|Undoing Things 1]] — reset, revert and restore
- [[git/git-troubleshooting|Troubleshooting]] — the symptom-first version of this note
- [[git/05-how-git-works|How Git Actually Works]] — why nothing is really gone until `gc` runs
- [[git/index|Git course map]]

## About this lesson
<!-- bite: 4407e49f-bfa9-491b-b5a3-6bd3f2a75876 -->

- **Not run yet:** the steps haven't been run, so the outputs here are what Git should print, not what it printed. Listed in labs/README.md, "Labs not run yet".

**Level:** Intermediate. **Covers:** The reflog as a safety net, finding lost commits, `ORIG_HEAD`, stashing, and five recoveries drilled on a throwaway copy. Part 2 of 2 on undoing things. **Position:** Lesson 11 of 19, part 2, the rest of the disaster drill in `drill/`.
