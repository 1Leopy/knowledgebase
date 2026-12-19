---
id: 0c6a7e73-37df-48f7-8a56-62bbd44f3605
---

# Investigating History 2: Finding the Bad Commit with Bisect

**Git bisect is a search for the commit that broke something: it tests the commit in the middle of a range, and each answer throws away half of what is left.**

## Before you start
<!-- bite: e40219a0-2e1e-4702-954a-eebec7ed44f9 -->

You need [[git/10-investigating-history-1|Investigating History 1]] done: `check-prices.sh` committed and pushed in `mama-put-menu`.

After this lesson you will be able to:

- find the commit that broke something with `git bisect`, by hand;
- let `git bisect run` do the whole search with a test script.

## What bisect is
<!-- bite: b2b3f2d8-8d87-4956-b594-015421b89909 -->

Part 1 asked the history questions you already knew how to phrase: who changed this line, which commit added that word. But what if all you know is that the check passed a month ago and fails today, with thirty commits in between?

Reading thirty commits one by one is slow. Bisect asks you about one commit in the middle, and your answer throws away half of what's left. This lesson does it by hand first, then hands the whole search to a script.

## Think of it like this
<!-- bite: 811757a3-06ee-45c1-a8f9-90e2b87bf79b -->

Think of a long ledger where one wrong sum was carried forward: every page after the mistake is wrong, and every page before it is right. Open the middle and check the total. Wrong means the mistake is earlier; right means it's later. Each check halves the pages left.

**Where the analogy stops working.** A ledger page can be checked by eye; a commit needs a test run, and bisect can run that test for you. And bisect trusts the same rule as the ledger: once bad, always bad. A bug that comes and goes confuses it.

## Where we stopped
<!-- bite: a2ff5537-a8ca-4016-8f6d-7bbc1e4bcb31 -->

`mama-put-menu` has `check-prices.sh` committed and pushed. This lesson works in a throwaway repository, `bisect-practice`, with 30 commits and one bad price somewhere in them, so `mama-put-menu` doesn't change.

## Terms used in bisect
<!-- bite: f278b71e-b5d6-49c1-85d0-16a4bbe013b3 -->

1. **Bisect**: Searching history by halving. You mark commits good or bad, and Git checks out the midpoint each time until one commit is left.
2. **First bad commit**: The oldest commit where the bug is present, the one `git bisect` ends by naming. Everything before it is good.

## Git bisect — finding bugs with binary search
<!-- bite: 5cf07e87-2c1e-4d29-9c05-5a80fffa4163 -->

`git bisect` performs a binary search through commit history to find the commit that introduced a bug. Instead of manually checking commits, you tell Git "good" or "bad" and it narrows down to the culprit in O(log n) steps.

## Git bisect — finding bugs with binary search: the commands
<!-- bite: 95eec6f5-a393-42ce-a7b5-15b8a69346f0 -->

These are the commands for one bisect session by hand, then a full example:

```bash
git bisect start                       # Start bisect session
git bisect bad                         # Current commit has the bug
git bisect good v1.0.0                 # v1.0.0 was working
# Git checks out the midpoint commit

# Test the code, then:
git bisect good                        # This commit is fine
git bisect bad                         # This commit has the bug
# Repeat until Git identifies the first bad commit

git bisect reset                       # End session, return to original HEAD

# Full example:
git bisect start
git bisect bad HEAD                    # Current HEAD is broken
git bisect good HEAD~50                # 50 commits ago it was working
# Git will need ~6 steps (log2(50)) to find the bad commit
```

## Automated bisect
<!-- bite: 3267c867-b4cc-4ed4-bdd6-05a57f8e5043 -->

```bash
# If you have a test script that exits 0 (pass) or non-zero (fail):
git bisect start
git bisect bad HEAD
git bisect good v1.0.0
git bisect run ./test.sh               # Automatically bisects using the script

# The script receives each commit as the working directory
# and should exit 0 if good, 1 if bad, 125 if the commit can't be tested
```

## Seeing bisect halve the commits
<!-- bite: 2a489f7f-7449-4d4b-9c26-ea7d29283dd9 -->

The search from Step 2, range by range:

![A chain of shrinking ranges starting from 30 commits with day 1 good as opening-day, day 19 the first bad commit and day 30 bad at HEAD, halving through about 15, then 7, then 3 commits until the Update zobo price commit is named first bad.](images/git-bisect.svg)

## Step 1: get the bisect repo
<!-- bite: 9ef6d7b8-1477-43e2-b8ec-b01dba04e8c9 -->

```bash
cd ~/git-practice
curl -O https://raw.githubusercontent.com/kingsleydaprime/knowledgebase/main/git/data/make-bisect.sh
bash make-bisect.sh
cd bisect-practice
./check-prices.sh
git log --oneline | wc -l
```

The check should fail with `bad price for zobo: '6OO'`: the letter O twice, which looks like 600 but isn't a number. There are 30 commits. The first one is tagged `opening-day`, and it passed.

**Done when:** you've seen the failure and know there are 30 commits to search.

## Step 2: bisect by hand
<!-- bite: 56a0bef1-5a18-49b0-befe-b0f1f2a026a4 -->

```bash
git bisect start
git bisect bad                  # the current commit is broken
git bisect good opening-day     # this one was fine
```

Git checks out a commit halfway between. Run `./check-prices.sh`, then type `git bisect good` or `git bisect bad` depending on the result. Repeat. With 30 commits it takes about 5 rounds, because each answer halves what's left.

**Done when:** Git prints `<hash> is the first bad commit` and the message is "Update zobo price". Then `git bisect reset` to go back to `main`.

## Step 3: let bisect run the test
<!-- bite: eaaedb80-ec25-4d3d-b4a0-e04c1c480961 -->

```bash
git bisect start HEAD opening-day
git bisect run ./check-prices.sh
git bisect reset
```

`bisect run` uses the script's exit code: 0 means good, anything from 1 to 127 except 125 means bad. That's why `check-prices.sh` ends with `exit "$status"`.

**Done when:** it names the same commit as Step 2 without you typing good or bad once.

## Your repo so far
<!-- bite: 5e549e61-93c3-490c-bdee-c7e7a0047e33 -->

No change to `mama-put-menu` in this lesson. In `~/git-practice`: `bisect-practice/`, which you can delete.

---

## Check your understanding
<!-- bite: 9a957bc5-d741-4a3a-9706-61d9e6436119 -->

Try each one before you open the answer.

1. <!-- q: exact id="ac31e650" answer="7" -->
   You start `git bisect` with the current commit bad and a commit 100 commits back good. About how many good/bad tests does Git need, at most, to find the first bad commit?

   <details><summary>Answer</summary>

   About 7, because 2⁷ = 128 is the first power of 2 at or above 100. Each test halves the range that's left, so it takes log₂(100) ≈ 6.6 steps, rounded up.

   </details>

2. <!-- q: open id="161f6546" -->
   You have a script `test.sh` that exits 0 when the bug is absent and 1 when it is present. How does `git bisect run` save you work?

   <details><summary>Answer</summary>

   After `git bisect start`, `git bisect bad` and `git bisect good <commit>`, run `git bisect run ./test.sh`. Git checks out each midpoint, runs the script, and reads its exit code as good (0) or bad (1–127, except 125, which means "can't test this one, skip it"). It repeats until it names the first bad commit, with no manual testing. Finish with `git bisect reset`.

   </details>

3. <!-- q: mcq id="7e2a9c51" -->
   During `git bisect run ./test.sh`, the script exits with code 125 on one commit because that commit doesn't build. What does bisect do with that commit?

   - [ ] Marks it bad
   - [ ] Marks it good
   - [x] Skips it and tests a commit next to it
   - [ ] Stops the whole search

   <details><summary>Answer</summary>

   It skips it. Exit code 125 means "this commit can't be tested", so bisect picks a nearby commit instead. 0 means good, and any other code from 1 to 127 means bad.

   </details>

4. <!-- q: exact id="c83f0b46" answer="git bisect good" -->
   You started a bisect with `HEAD` bad and `opening-day` good. Git checks out a commit in the middle, you run `./check-prices.sh`, and it prints `all prices ok`. What do you type next?

   <details><summary>Answer</summary>

   `git bisect good`. The check passed, so this commit is fine, and the first bad commit must come after it.

   </details>

## Before moving on
<!-- bite: 4f31c3f6-4a03-4d45-9a05-6700cf0e9093 -->

`bisect` halves the search until one commit is left: about 5 tests for 30 commits, 7 for 100. A script that exits 0 or 1 lets bisect do it alone.

**Next:** [[git/11-undoing-things-1|Undoing Things 1]]. You can now find a bad commit. Next you undo things, including the mistakes that look permanent, in a drill where you break a repository on purpose.

## Related
<!-- bite: 61f17370-f310-4e8a-93b1-5dd4db56bfcd -->

- [[git/10-investigating-history-1|Investigating History 1]] — `log`, `diff` and `blame`, for when you know what to ask
- [[programming-fundamentals/10-errors-and-debugging|Errors and Debugging]] — halving the search, in code instead of history
- [[git/git-troubleshooting|Troubleshooting]] — when investigation turns into recovery
- [[git/index|Git course map]]

## About this lesson
<!-- bite: bd4a5127-25ed-45dd-a899-7214463406e7 -->

- **Not run yet:** the steps haven't been run, so the outputs here are what Git should print, not what it printed. Listed in labs/README.md, "Labs not run yet".

**Level:** Intermediate. **Covers:** `git bisect` by hand and with `git bisect run`, finding the commit that broke something by binary search. Part 2 of 2 on investigating history. **Position:** Lesson 10 of 19, part 2; it works in a throwaway `bisect-practice` repository, so `mama-put-menu` doesn't change.
