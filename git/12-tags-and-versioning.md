---
id: 9867fd3d-5a0a-4c6f-9979-86f4f988489b
---

# Tags and Versioning

**A tag is a permanent name you stick on one commit, such as v1.2.0, to mark a release.**

## Before you start
<!-- bite: b6f26052-f4db-4f1c-a8b2-c9d543cfc17e -->

You need [[git/11-undoing-things|Undoing Things]] done, and `mama-put-menu` pushed to its remote from [[git/09-remotes-and-collaboration|Remotes and Collaboration]].

After this lesson you will be able to:

- make an annotated tag and tell it apart from a lightweight one;
- read `git describe`;
- push tags, and write a changelog between two of them.

## What a tag is
<!-- bite: 454df51d-d502-4f24-a446-43d4fabe18ec -->

A history with no marks is hard to release from: which commit was the menu Mama Put actually served last month? A tag sticks a permanent name on one commit for exactly that moment. Versioning is the system for choosing those numbers, so a jump from 1.1.0 to 2.0.0 tells users a breaking change is inside before they upgrade.

## Think of it like this
<!-- bite: d6e265a3-b927-4443-aeb5-5948db3ba1ed -->

When your phone says an app updated from 4.1 to 5.0, that version number came from a system like this: a name stuck on one release, with the size of the change readable from the number itself.

**Where the analogy stops working.** An app-store version is just a label in a shop listing; a Git tag is stored in the repository, and an annotated tag also records who tagged it, when and why.

## Where we stopped
<!-- bite: 644263be-caf2-48a5-8074-2beb9d35e588 -->

`mama-put-menu` has the full menu, a price checker and a shared copy. Nothing in its history is marked as a release.

## Terms used in tags and versioning
<!-- bite: e987fd7c-d7d4-4ee1-8d70-dd4aa8cbef97 -->

1. **Lightweight tag**: Just a named pointer to a commit, like a branch that does not move. It carries no message, date or tagger.
2. **Annotated tag**: A full Git object of its own, with tagger name, email, date and message, and optionally a signature. Use annotated tags for releases.
3. **Semantic versioning**: Semantic versioning is also known as **SemVer**. It is a numbering contract in three numbers, major, minor and patch, promising what kind of change a release contains.
4. **Major, minor and patch**: The three SemVer numbers. Major means a breaking change, minor means a backwards-compatible feature, and patch means a backwards-compatible fix.
5. **Pre-release**: A version before the release itself, such as 2.0.0-alpha.1 or 2.0.0-rc.1. It always counts lower than the release with the same numbers.
6. **Changelog**: A file listing what changed in each release, newest first. It is written from the commits between two tags.

## Lightweight vs annotated tags
<!-- bite: e963fdbd-d13b-4bc0-8274-efc7755d1776 -->

**Lightweight tag** — just a named pointer to a commit. Like a branch that doesn't move. No metadata.

**Annotated tag** — a full Git object with tagger name, email, date, message, and optionally a GPG signature. Use for releases.

## Making and listing tags
<!-- bite: 1ca4b055-8ea7-4d49-991d-882958c7738c -->

These commands make each kind of tag, then list and inspect the tags you have.

```bash
# Lightweight
git tag v1.0.0                         # Tag current commit
git tag v1.0.0 a1b2c3d                 # Tag a specific commit

# Annotated (use for releases)
git tag -a v1.0.0 -m "Release 1.0.0"  # Annotated tag
git tag -a v1.0.0 a1b2c3d -m "Release 1.0.0"  # Specific commit

# Signed (requires GPG setup — see lesson 19, Hooks and Signing)
git tag -s v1.0.0 -m "Release 1.0.0"

# Listing tags
git tag                                # List all tags
git tag -l "v1.*"                      # List matching pattern
git tag -n                             # List with tag messages

# Inspecting
git show v1.0.0                        # Show tag and tagged commit
```

## Pushing, deleting and checking out tags
<!-- bite: 706fc4cc-4574-4b07-adb2-8e1d2144de96 -->

A tag stays on your computer until you push it. These commands push tags, delete them, and open the code as it was at a tag.

```bash
# Pushing tags
git push origin v1.0.0                 # Push specific tag
git push origin --tags                 # Push all tags
git push origin --follow-tags          # Push only annotated tags

# Deleting tags
git tag -d v1.0.0                      # Delete local tag
git push origin --delete v1.0.0        # Delete remote tag

# Checking out a tag (detached HEAD)
git checkout v1.0.0
git checkout -b hotfix/1.0.1 v1.0.0   # Create branch from tag
```

## Seeing annotated and lightweight tags
<!-- bite: 28d88313-69c8-42ab-81c6-5dcf923ae46b -->

Two kinds of name for the same commit:

![A timeline where the annotated tag v0.1.0 is its own object pointing at the first menu commit, one later commit is described by git describe as v0.1.0 then 1 commit then its hash, and the annotated v0.2.0 tag marks that newer commit as the minor release.](images/git-tags.svg)

## Semantic versioning with tags
<!-- bite: 846a446f-f91d-447c-9f82-4b9f63b270b2 -->

```bash
# MAJOR.MINOR.PATCH
# v1.0.0 — initial release
# v1.0.1 — patch (bug fix, backwards compatible)
# v1.1.0 — minor (new feature, backwards compatible)
# v2.0.0 — major (breaking change)

# Pre-release versions
git tag -a v2.0.0-alpha.1 -m "Alpha 1"
git tag -a v2.0.0-rc.1 -m "Release Candidate 1"
```

---

---

## The SemVer contract
<!-- bite: 853e2bdd-69fc-4daf-bfb4-ef305e95810f -->

SemVer (`MAJOR.MINOR.PATCH`) is a communication tool — it tells users of your software what kind of change to expect:

```text
v1.0.0   Initial stable release
v1.0.1   Bug fix — update safely, nothing will break
v1.1.0   New feature — update safely, you get new capabilities
v2.0.0   Breaking change — read the migration guide before updating

Pre-release identifiers (lower precedence than the release):
v2.0.0-alpha.1   → v2.0.0-alpha.2   → v2.0.0-beta.1   → v2.0.0-rc.1   → v2.0.0
```

The contract: if you depend on `^1.2.3` (npm) or `~>1.2` (bundler), you expect `1.2.4` and `1.3.0` to be safe updates. When the major version bumps, you read the changelog before upgrading.

## Tagging releases with Git
<!-- bite: c5a4907a-6b92-4a0f-8cf9-aa176edae3ba -->

A release gets an annotated tag, with a message listing what changed in it.

```bash
# Annotated tag for releases (recommended — stores tagger, date, message)
git tag -a v1.2.3 -m "Release 1.2.3

- Add user authentication
- Fix payment timeout issue
- Improve error messages"

# Sign a tag (if you've set up GPG)
git tag -s v1.2.3 -m "Release 1.2.3"

# Tag a specific commit (not HEAD)
git tag -a v1.2.3 a1b2c3d -m "Release 1.2.3"
```

## Tagging releases with Git: sharing and managing them
<!-- bite: 68b3eb33-e09c-4b9d-ac43-e1eb1db2c1e7 -->

Once the release is tagged, you push the tag so others see it, and list, delete or check it out the same way as any tag.

```bash
# Push tags
git push origin v1.2.3      # push specific tag
git push origin --tags      # push all tags
git push --follow-tags      # push commits AND annotated tags

# List tags
git tag                     # all tags
git tag -l "v1.*"           # filter
git tag -n                  # with messages
git show v1.2.3             # show tag details and tagged commit

# Delete tags
git tag -d v1.2.3
git push origin --delete v1.2.3

# Checkout a tag (detached HEAD)
git checkout v1.2.3
git checkout -b hotfix/v1.2.4 v1.2.3   # branch from a tag
```

## Automating versions from conventional commits
<!-- bite: 599e548a-2331-4fa8-93f1-23ae203ac41e -->

When all commits follow Conventional Commits format, tools can automatically determine the next version:

```text
feat: add payment webhook          → 1.0.0 → 1.1.0  (MINOR bump)
fix: handle null in auth           → 1.1.0 → 1.1.1  (PATCH bump)
feat!: change auth token format    → 1.1.1 → 2.0.0  (MAJOR bump)
  BREAKING CHANGE: tokens are now JWT
docs: update readme                → no version change
chore: update deps                 → no version change
```

**Tools:**

## Automating versions from conventional commits: standard-version (standalone)
<!-- bite: 7d745af9-d3ae-4253-bb43-8e09c66d6e23 -->

```bash
# standard-version (standalone)
npx standard-version           # auto-bump version, generate CHANGELOG, create tag
npx standard-version --dry-run # preview what would happen
npx standard-version --release-as minor   # force a specific bump type

# semantic-release (automated, runs in CI)
# Configured in .releaserc or package.json
# Runs on CI, analyses commits, creates tags and GitHub releases automatically
```

**`package.json` with standard-version:**

## Automating versions from conventional commits: the file
<!-- bite: 33c14f18-c97d-47c6-be61-03d836e98964 -->

```json
{
  "scripts": {
    "release": "standard-version",
    "release:minor": "standard-version --release-as minor",
    "release:major": "standard-version --release-as major",
    "release:patch": "standard-version --release-as patch"
  }
}
```

## CHANGELOG generation
<!-- bite: a6c2a777-7557-46f3-ab3a-5842e5f2afbb -->

```bash
# standard-version automatically generates CHANGELOG.md on each release
# Organised by version, with sections for features, fixes, and breaking changes

# Example generated CHANGELOG.md:
# ## [1.2.0] - 2026-01-15
# ### Features
# - **auth:** add JWT refresh token rotation (#142)
# - **payments:** add Paystack webhook support (#138)
# ### Bug Fixes
# - **auth:** handle null user in middleware (#145)
# ### BREAKING CHANGES
# - **api:** response format for /users changed
```

## Version badges and release notes
<!-- bite: 2975ca33-d939-4683-afa9-a61c80ff7551 -->

When you push an annotated tag, create a GitHub Release to add notes and attach binary assets:

```bash
# Via GitHub CLI
gh release create v1.2.3 \
  --title "Release 1.2.3" \
  --notes "## What's Changed
  - Add user authentication
  - Fix payment timeout
  
  **Full Changelog**: https://github.com/org/repo/compare/v1.2.2...v1.2.3"

# Attach build artifacts
gh release create v1.2.3 \
  --notes "Release notes" \
  ./dist/app-linux-x64 \
  ./dist/app-macos-arm64

# Auto-generate notes from PR titles and commit messages
gh release create v1.2.3 --generate-notes
```

## Step 1: tag the first release
<!-- bite: 5022f971-b279-4ca6-84a5-887c1333ed32 -->

```bash
cd ~/git-practice/mama-put-menu
git switch main
git tag -a v0.1.0 -m "First menu: rice, drinks, soups"
git show v0.1.0 | head -8
```

The output should start with `tag v0.1.0`, `Tagger: ...` and your message, then the commit. Compare a lightweight tag:

```bash
git tag try-light
git cat-file -t try-light     # commit: just a name for a commit
git cat-file -t v0.1.0        # tag: an object of its own, with who, when and why
git tag -d try-light
```

**Done when:** `git tag` lists only `v0.1.0`.

## Step 2: one change later, describe it
<!-- bite: 464972c8-271d-4fbe-9af9-f1891e5eb580 -->

Add `- Ofada rice` to `menu.md` and `ofada rice,2000` to `prices.csv`, then:

```bash
./check-prices.sh
git commit -am "Add ofada rice"
git describe
```

`git describe` should print something like `v0.1.0-1-g4d5e6f7`: one commit since `v0.1.0`, at commit `4d5e6f7`. Build tools use this as a version number between releases.

**Done when:** you can read each part of your `describe` output.

## Step 3: release 0.2.0 and push the tags
<!-- bite: 35489ef2-be91-4bd6-b621-3fa4c894b5d0 -->

Adding a dish adds something without breaking what was there, so by [the SemVer contract](#the-semver-contract) it's a minor release. (What would be a major one? Removing a dish someone orders every day.)

```bash
git tag -a v0.2.0 -m "Adds ofada rice"
git push
git push origin v0.1.0 v0.2.0
git ls-remote --tags origin
```

Tags aren't pushed by a plain `git push`; you push them by name.

**Done when:** `ls-remote` lists both tags.

## Step 4: a changelog between two tags
<!-- bite: 8e17d4da-0c77-4832-a7cb-6f95a45d96c7 -->

```bash
git log --oneline v0.1.0..v0.2.0
```

From that, write `CHANGELOG.md` by hand:

```markdown
# Changelog

## 0.2.0
- Added ofada rice (2000 naira).

## 0.1.0
- First menu: rice, swallow, drinks and soups, with a price checker.
```

Commit it with `git commit -m "Add a changelog"` and push.

**Done when:** `git log --oneline -1` shows the changelog commit, and `git describe` now says `v0.2.0-1-g...`.

## Your repo so far
<!-- bite: 54d065af-a724-4488-a246-0ea378f86f7e -->

```text
mama-put-menu/
├── CHANGELOG.md     NEW
├── check-prices.sh
├── menu.md          + ofada rice
├── prices.csv       + ofada rice,2000
└── README.md
```

Tags `v0.1.0` and `v0.2.0`, both pushed.

---

## Check your understanding
<!-- bite: 20f7b485-26f5-483e-8771-4b4354414ac5 -->

Try each one before you open the answer.

1. <!-- q: exact id="349e2992" answer="2.4.4" accept="v2.4.4" -->
   A library is at version 2.4.3. The next release only fixes a bug and changes nothing else. What is the new version?

   <details><summary>Answer</summary>

   2.4.4. A backwards-compatible bug fix bumps patch.

   </details>

2. <!-- q: exact id="4aa5fe85" answer="2.5.0" accept="v2.5.0" -->
   A library is at version 2.4.3. The next release adds a new feature and breaks nothing. What is the new version?

   <details><summary>Answer</summary>

   2.5.0. A backwards-compatible feature bumps minor and resets patch to 0.

   </details>

3. <!-- q: exact id="347baf2d" answer="2.0.0" accept="v2.0.0" -->
   A project is at 1.7.2. These commits go into the next release: `fix: handle empty cart`, `feat!: change the login response format`, `docs: update readme`. Following Conventional Commits, what is the new version?

   <details><summary>Answer</summary>

   2.0.0. The `!` marks a breaking change, which bumps major and resets minor and patch. The fix alone would give 1.7.3, but the largest bump wins. `docs` changes no version.

   </details>

4. <!-- q: mcq id="f4806e6e" -->
   Why use an annotated tag rather than a lightweight one for a release?

   - [ ] Annotated tags move with the branch
   - [x] Annotated tags are full objects with the tagger, date, message and optional signature
   - [ ] Lightweight tags can't be pushed
   - [ ] Annotated tags take less space

   <details><summary>Answer</summary>

   An annotated tag records who tagged it, when and why, and can be signed. A lightweight tag is only a name pointing at a commit. `git push --follow-tags` also pushes only annotated tags.

   </details>

5. <!-- q: mcq id="29d5447b" -->
   Put these in order from lowest to highest version: `2.0.0`, `2.0.0-rc.1`, `2.0.0-alpha.1`, `2.0.0-beta.1`. Which is the lowest?

   - [x] `2.0.0-alpha.1`
   - [ ] `2.0.0-beta.1`
   - [ ] `2.0.0-rc.1`
   - [ ] `2.0.0`

   <details><summary>Answer</summary>

   `2.0.0-alpha.1`. The order is alpha, beta, rc, then the release. A pre-release is always lower than the release with the same numbers.

   </details>

## Before moving on
<!-- bite: a1582db2-a77a-42d4-b3cb-d96b1b2ddb22 -->

A tag is a permanent name for one commit; an annotated tag also records who made it, when and why, so use those for releases. Version numbers promise something: major breaks, minor adds, patch fixes.

**Next:** [[git/13-conventions-and-hygiene|Conventions and Hygiene]]. Your changelog was written by hand from commit messages like "Add ofada rice". Next you write messages that say what kind of change each is, so a tool could write the changelog for you.

## Related
<!-- bite: ad5a9d1d-44e3-47fb-ae90-63679bcf7bfd -->

- [[git/13-conventions-and-hygiene|Conventions and Hygiene]] — the commit types that drive an automated version bump
- [[git/16-github-and-ci-2|GitHub and CI 2]] — tagging and releasing from a pipeline
- [[git/17-the-github-cli|The GitHub CLI]] — `gh release create --generate-notes` in context
- [[git/19-hooks-and-signing|Hooks and Signing]] — signed tags
- [[git/index|Git course map]]

## About this lesson
<!-- bite: 0ff54d49-9196-4f68-a3c2-a73f1ed4451b -->

- **Not run yet:** the steps haven't been run, so the outputs here are what Git should print, not what it printed. Listed in labs/README.md, "Labs not run yet".

**Level:** Intermediate. **Covers:** Lightweight vs annotated tags, and the semantic versioning contract they encode — including automating versions and changelogs from conventional commits. **Position:** Lesson 12 of 19, step 11 of the practice repository.
