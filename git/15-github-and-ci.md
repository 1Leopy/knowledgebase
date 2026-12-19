---
id: 7f8bb123-c851-4949-a99a-4f940264160d
---

# GitHub as a Platform, and Git in CI

**GitHub is a website that hosts Git projects and adds team features such as pull requests, reviews and rules about who can change what.**

## Before you start
<!-- bite: c02e5129-8369-4934-b70e-1eaeefab3183 -->

You need [[git/14-branching-strategies|Branching Strategies]] done: `CONTRIBUTING.md` on `main`. You also need a free GitHub account, and a way to push to it: an SSH key added to GitHub under **Settings → SSH and GPG keys** (make one with `ssh-keygen -t ed25519` if `~/.ssh/id_ed25519.pub` doesn't exist).

After this lesson you will be able to:

- put a repository on GitHub next to an existing remote;
- run `check-prices.sh` on every push and pull request;
- protect `main` so a failing change can't reach it, and see that happen.

## What GitHub and CI are
<!-- bite: f87813a0-e088-42b1-9c15-222f5dccf865 -->

A written rule on your laptop enforces itself not at all: anyone with write access can still push straight to `main`, force-push over history, or merge a change whose price check fails. Who could refuse the change itself, before it lands, even from the person who wrote the rule? A hosting site running checks on every push can, and that pair of machinery is GitHub plus CI.

CI, which is also known in full as continuous integration, means having tests and checks run automatically every time someone pushes code. Together they stop broken code from slipping into the main version unnoticed.

## Think of it like this
<!-- bite: a2d8bad1-4ca1-4146-8714-4d78bc823f18 -->

Think of a market gate with a checker. Deliveries for the main stall arrive through the gate, the checker runs through the delivery notes against the order, and the stall keeper refuses anything that fails, however senior the driver is.

**Where the analogy stops working.** A gate checker can be persuaded or bypassed with a key; the ruleset refuses the push itself, and with administrators included it refuses even the person who wrote the rule.

## Where we stopped
<!-- bite: eb3b08fe-e2ea-4ed0-8c27-888d8faaf1d4 -->

`mama-put-menu` follows GitHub Flow, with a written rule to run the checker. Its only remote is the folder `remote/mama-put-menu.git`, and nothing enforces the rule.

## Terms used in GitHub and CI
<!-- bite: c4f317bb-3253-4a67-9e5c-27fe4a6f0502 -->

1. **Pull request**: A pull request is also known as a **PR**. It is a proposed merge of one branch into another, reviewed on the hosting site before it lands.
2. **Continuous integration**: Continuous integration is also known as **CI**. It is tests and checks run automatically on every push and pull request.
3. **Status check**: A named check a change must pass before merging, such as the price checker run by CI. Its result gates the merge button.
4. **Branch protection**: Rules on a branch that refuse some pushes, such as requiring a pull request, a passing check, or no force pushes. The newer form is a ruleset.
5. **Ruleset**: The newer GitHub form of branch protection. One ruleset can target several branches and carries its own bypass list.
6. **CODEOWNERS**: A file at `.github/CODEOWNERS` naming who must review changes to each path. Reviewers are requested automatically when a pull request touches their paths.

## Why branch protection matters
<!-- bite: 09b1e644-cf34-417c-bfab-87b1ebca1706 -->

Without protection, anyone with write access can push directly to `main`, force-push over history, or delete the branch. Protection rules enforce your team's branching strategy at the GitHub level — they apply even to admins (optionally) and cannot be bypassed by individual developers.

## Recommended settings for `main`
<!-- bite: 26d116ee-9da1-4368-be90-6a22d7ba432d -->

Branch protection rules live under the repository's settings. These are the core protections to switch on for `main`:

```text
Settings → Branches → Add branch protection rule

Branch name pattern: main

Core protections:
☑ Require a pull request before merging
    Required approvals: 1 (small team) | 2 (larger team)
    ☑ Dismiss stale pull request approvals when new commits are pushed
    ☑ Require review from Code Owners (if CODEOWNERS file exists)
    ☑ Require approval of the most recent reviewable push

☑ Require status checks to pass before merging
    ☑ Require branches to be up to date before merging
    Required status checks: (these are your CI job names)
      - CI / Lint & Format
      - CI / Unit Tests
      - CI / Integration Tests
      - CI / Build Docker Image

☑ Require conversation resolution before merging
```

## Recommended settings for `main`: quality, security and danger zone
<!-- bite: 638c826c-3931-4a69-954c-0bda00519f64 -->

The rest of the settings keep history clean, stop anyone getting around the rules, and block force pushes and deletions.

```text
Quality controls:
☑ Require linear history
    (enforces squash or rebase merge — no merge commits on main)

☑ Require signed commits
    (GPG or SSH signed — proves identity, not just email header)

Security:
☑ Do not allow bypassing the above settings
    ☑ Include administrators
    (even you cannot force-push to main)

Danger zone:
☐ Allow force pushes     ← leave unchecked
☐ Allow deletions        ← leave unchecked
```

## CODEOWNERS
<!-- bite: 7c08fe6d-3213-4cc4-a777-08b2f393f132 -->

The `.github/CODEOWNERS` file defines who must review changes to specific files or directories. Reviewers are automatically requested when a PR touches those paths.

## CODEOWNERS: an example file
<!-- bite: 1fd3c78b-850d-46c5-9245-a5c83667f088 -->

Here is an example file. Each line is a path pattern, then the people or teams who must review changes to it.

```text
# .github/CODEOWNERS

# Default: any change requires review from backend-team
*                           @org/backend-team

# Auth and security code requires security team review
/src/auth/                  @org/security-team
/src/middleware/             @org/security-team

# Payment code requires both payments team and a finance lead
/src/payments/              @org/payments-team @finance-lead

# CI/CD changes require devops review
/.github/                   @org/devops-team
/Dockerfile                 @org/devops-team
/docker-compose*.yml        @org/devops-team

# Migrations require DBA or tech lead sign-off
/migrations/                @tech-lead @dba-team

# Documentation managed by docs team
/docs/                      @org/docs-team
/index.md                  @org/docs-team
```

## Setting merge strategy
<!-- bite: bceb6682-3dcf-4362-94e6-ce57416ea3a4 -->

Enforce a specific merge strategy to maintain clean history:

```text
Settings → General → Pull Requests

For GitHub Flow (squash history):
  ☐ Allow merge commits    ← disable
  ☐ Allow rebase merging   ← disable
  ☑ Allow squash merging   ← only this
  
  Squash merge commit title: Pull request title
  Squash merge commit message: Pull request body

For feature-branch preservation:
  ☐ Allow merge commits
  ☑ Allow rebase merging   ← clean linear history with individual commits
  ☐ Allow squash merging

Auto-delete head branches:
  ☑ Automatically delete head branches   ← clean up after merge
```

## Rulesets (Newer, more powerful)
<!-- bite: a2cbae3f-6b22-46b0-bee2-ec4489a79be5 -->

GitHub Rulesets (generally available since 2023) replace branch protection rules for organisations. They can target multiple branches with a single rule and have bypass lists for specific roles.

## Rulesets (Newer, more powerful): an example ruleset
<!-- bite: cc59b54f-c923-4559-8a86-27ec17b0e970 -->

Here is an example ruleset that protects `main` and every `release/` branch with one rule.

```text
Settings → Rules → Rulesets → New branch ruleset

Name: Production Branch Protection
Enforcement: Active
Bypass list: Role: Organization admin (emergency bypass)

Target branches:
  Include by pattern: main
  Include by pattern: release/**

Rules:
  ☑ Restrict deletions
  ☑ Require linear history
  ☑ Require signed commits
  ☑ Require a pull request before merging
    Required approvals: 2
    ☑ Dismiss stale reviews on push
  ☑ Require status checks
    Required checks: CI, Security Scan
  ☑ Block force pushes
```

## Pull request best practices
<!-- bite: d6f5b9d2-4fbf-4f25-b69c-e52e96ea53d3 -->

A good pull request is easy to review and easy to trust later:

```text
A good PR:
- Has a clear title following conventional commits format
- Has a description explaining WHY (not just what the diff shows)
- References the issue/ticket it closes
- Is small — ideally < 400 lines of diff
- Has tests covering the changes
- Has no unresolved console.logs, TODOs from this PR, or debug code
- Is self-reviewed by the author before requesting review
```

## Pull request best practices: a description template
<!-- bite: d8cb1dcc-710a-4e94-ac40-d17921b627f2 -->

A description template gives every pull request the same sections, so reviewers know where to look.

```text
PR description template:
## What
Brief description of what changed.

## Why
The motivation and context. What problem does this solve?

## How
Any non-obvious implementation details worth explaining.

## Testing
How was this tested? What edge cases were considered?

## Screenshots (if UI changes)

Closes #42
```

## Git in CI/CD pipelines
<!-- bite: 0b02af29-9c14-4d40-91f8-ef84509db5ed -->

CI systems (GitHub Actions, GitLab CI, Jenkins) clone your repository, run jobs, and interact with Git. Understanding how they check out code and what git information is available prevents common pipeline bugs.

## Checkout depth — shallow vs full
<!-- bite: cfb96533-10f1-4531-952a-9c01149360f6 -->

By default, `actions/checkout` does a shallow clone (depth=1) — only the latest commit. This is fast but breaks commands that need history:

## Checkout depth — shallow vs full: the three options
<!-- bite: 8d9eb6d0-6c75-47c2-b695-2bd03714a378 -->

You choose the depth on the checkout step of the workflow file. There are three options:

```yaml
# Shallow clone (default) — fast, but git log only shows one commit
- uses: actions/checkout@v4

# Full clone — needed for changelog generation, git log, version tools
- uses: actions/checkout@v4
  with:
    fetch-depth: 0   # 0 = full history

# Specific depth — for git log last N commits
- uses: actions/checkout@v4
  with:
    fetch-depth: 50

# Why full history matters:
# - semantic-release needs history to determine version bumps
# - git log --oneline to generate changelogs
# - git describe to get the last tag
# - Checking if a file changed since last release
```

## Git information available in pipelines
<!-- bite: f254c85a-8e3a-4a10-aef7-0f8ca49eb902 -->

```yaml
# Common git values available via github context
${{ github.sha }}          # current commit SHA (full)
${{ github.ref }}          # refs/heads/main or refs/tags/v1.0.0
${{ github.ref_name }}     # main or v1.0.0
${{ github.event.before }} # previous commit SHA (on push)

# Deriving values from git in a step
- name: Get git info
  run: |
    # Short SHA (first 7 chars) — common for image tagging
    SHORT_SHA=$(git rev-parse --short HEAD)
    echo "short_sha=$SHORT_SHA" >> $GITHUB_OUTPUT

    # Last tag reachable from HEAD
    LAST_TAG=$(git describe --tags --abbrev=0 2>/dev/null || echo "v0.0.0")
    echo "last_tag=$LAST_TAG" >> $GITHUB_OUTPUT

    # Commits since last tag (for build numbers)
    COMMITS_SINCE=$(git rev-list $LAST_TAG..HEAD --count)
    echo "commits_since_tag=$COMMITS_SINCE" >> $GITHUB_OUTPUT

    # Branch name
    BRANCH=$(git rev-parse --abbrev-ref HEAD)
    echo "branch=$BRANCH" >> $GITHUB_OUTPUT
```

## Tagging from CI
<!-- bite: aeaee8bf-f416-4a8b-b8c1-3d36b4928c39 -->

```yaml
# Create and push a tag from a CI pipeline
- name: Create release tag
  run: |
    git config user.name "github-actions[bot]"
    git config user.email "github-actions[bot]@users.noreply.github.com"
    git tag -a "v${{ steps.version.outputs.value }}" \
      -m "Release v${{ steps.version.outputs.value }}"
    git push origin "v${{ steps.version.outputs.value }}"

# Using a ready-made third-party action
- uses: rickstaa/action-create-tag@v1
  with:
    tag: v${{ steps.version.outputs.value }}
    message: Release v${{ steps.version.outputs.value }}
```

## Committing back to the repository from CI
<!-- bite: 2761b3c2-3c0a-489c-8660-d0f94493452e -->

```yaml
# Bump version in package.json and commit back
- name: Bump version
  run: |
    git config user.name "github-actions[bot]"
    git config user.email "github-actions[bot]@users.noreply.github.com"
    npm version patch --no-git-tag-version
    git add package.json package-lock.json
    git commit -m "chore(release): bump version [skip ci]"
    git push

# IMPORTANT: [skip ci] prevents an infinite loop where the commit triggers CI again
# GitHub also respects [ci skip], [no ci], [skip actions]
```

## Detecting what changed
<!-- bite: 4ff914eb-4e41-4d03-86bd-a5f371f78528 -->

A pipeline can check which files a change touched, and skip the expensive steps when their files didn't change. The easiest way is a ready-made filter action.

```yaml
# Check if specific files changed — decide whether to run expensive steps
- name: Detect changes
  id: changes
  uses: dorny/paths-filter@v3
  with:
    filters: |
      backend:
        - 'src/**'
        - 'package*.json'
        - 'Dockerfile'
      docs:
        - 'docs/**'
        - '*.md'
      infra:
        - 'terraform/**'
        - '.github/workflows/**'
```

## Detecting what changed: using the result
<!-- bite: fca7403e-5f5b-41c4-852b-46781cbb1cfe -->

Later steps then run only when their filter matched.

```yaml
- name: Run backend tests
  if: steps.changes.outputs.backend == 'true'
  run: npm test

- name: Deploy docs
  if: steps.changes.outputs.docs == 'true'
  run: ./deploy-docs.sh
```

## Detecting what changed: with git diff
<!-- bite: f51cdf2d-a7f4-463b-813d-8783914bedbe -->

You can also detect a change yourself, with `git diff --name-only`.

```yaml
# Manual change detection with git diff
- name: Check if Dockerfile changed
  id: dockerfile
  run: |
    if git diff --name-only HEAD~1 HEAD | grep -q "Dockerfile"; then
      echo "changed=true" >> $GITHUB_OUTPUT
    else
      echo "changed=false" >> $GITHUB_OUTPUT
    fi

- name: Rebuild image (only if Dockerfile changed)
  if: steps.dockerfile.outputs.changed == 'true'
  run: docker build .
```

## PR validation — enforcing conventions in CI
<!-- bite: aff14a26-3cf8-482d-86bf-1ade56857a26 -->

```yaml
# Validate PR title follows Conventional Commits
- name: Validate PR title
  if: github.event_name == 'pull_request'
  run: |
    TITLE="${{ github.event.pull_request.title }}"
    PATTERN="^(feat|fix|docs|style|refactor|test|chore|perf|ci|build|revert)(\(.+\))?: .{1,72}"
    if ! echo "$TITLE" | grep -qE "$PATTERN"; then
      echo "❌ PR title does not follow Conventional Commits format"
      echo "Expected: type(scope): description"
      echo "Examples:"
      echo "  feat(auth): add JWT refresh tokens"
      echo "  fix(payments): handle timeout on Paystack webhook"
      exit 1
    fi
    echo "✅ PR title is valid"

# Check commits on the PR branch
- name: Lint commit messages
  uses: wagoid/commitlint-github-action@v6
  with:
    configFile: commitlint.config.js
```

## Git LFS in CI
<!-- bite: b7353e5b-4eff-40ed-9516-63562186b69d -->

Large file storage (LFS) stores large binary files outside the git history:

```bash
# Install LFS locally
git lfs install
git lfs track "*.psd"
git lfs track "*.zip"
git add .gitattributes
git commit -m "chore: configure LFS for design assets"
```

```yaml
# In GitHub Actions — checkout skips LFS files unless you ask for them
- uses: actions/checkout@v4
  with:
    lfs: true   # explicitly enable LFS (default is false for speed)
```

## Step 1: put it on GitHub
<!-- bite: c2d74415-efb2-4dbe-ac67-f5b904ee3d6a -->

On github.com, make a new **empty** repository called `mama-put-menu` (no README, no licence). Then:

```bash
cd ~/git-practice/mama-put-menu
git remote rename origin local
git remote add origin git@github.com:<your-username>/mama-put-menu.git
git push -u origin main
git push origin --tags
git remote -v
```

The folder remote keeps working as `local`; GitHub is now `origin`, which is where `gh` (next lesson) looks.

**Done when:** your repository's page shows the files, and the tags list shows `v0.1.0` and `v0.2.0`.

## Step 2: run the checker on every change
<!-- bite: 3f06c2f3-336d-41f4-81f0-29e7db5b0e14 -->

```bash
git switch -c ci/check-prices
mkdir -p .github/workflows
```

Save as `.github/workflows/check-prices.yml`:

```yaml
name: check prices
on:
  push:
    branches: [main]
  pull_request:
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: ./check-prices.sh
```

**Done when:** the file is saved at exactly `.github/workflows/check-prices.yml`; GitHub only looks there.

## Step 2: commit it and watch it run
<!-- bite: aa050641-9d21-498d-bc62-5ed342664962 -->

```bash
git add .github && git commit -m "ci: check prices on every change"
git switch main && git merge --no-ff ci/check-prices -m "Merge ci/check-prices"
git push && git branch -d ci/check-prices
```

**Done when:** the **Actions** tab shows a green "check prices" run.

## Step 3: protect main
<!-- bite: 7be0b617-6097-4612-a72f-d32581d823c4 -->

On GitHub: **Settings → Rules → Rulesets → New branch ruleset**. Name it `main`, set Enforcement to **Active**, add the target **Include default branch**, and tick:

- **Require a pull request before merging** (required approvals: 0, since you can't approve your own);
- **Require status checks to pass**, and add `check`;
- **Block force pushes**.

Leave the bypass list empty, so it applies to you too. Then test it:

```bash
git commit --allow-empty -m "chore: test the rule"
git push                      # rejected: GH013: Repository rule violations
git reset --hard origin/main
```

**Done when:** the direct push is rejected.

## Step 4: watch it catch a bad price
<!-- bite: 0e44ca79-5e7b-4a21-9522-baf372072c0c -->

```bash
git switch -c fix/plantain-price
```

Change plantain to `6OO` (letter O) on purpose, commit `fix: plantain is 600`, and `git push -u origin fix/plantain-price`. On GitHub, open a pull request. The check should go red, and the merge button should be blocked.

Now fix it: change `6OO` to `600`, commit `fix: use digits in plantain price`, push. The check goes green. Merge with **Squash and merge**, and delete the branch.

**Done when:** you've seen red, then green, and `main` has one squashed commit. Locally: `git switch main && git pull && git branch -D fix/plantain-price` (`-D`, because the squash means Git can't see it as merged).

## Seeing the gate on main
<!-- bite: ce2cdac1-1517-4ac9-ac67-33592cb54d4b -->

The red and green runs from Step 4, as one gate:

![A left-to-right chain where a ci/check-prices branch push opens a pull request, CI runs check-prices.sh with a bad 6OO price going red and good prices going green, a ruleset on main requires the check and blocks force pushes, and a passing change squash-merges with its branch deleted.](images/git-github-ci-gate.svg)

## Your repo so far
<!-- bite: 5790dbe3-558e-41ab-9225-adaa5bba22a4 -->

```text
mama-put-menu/
├── .github/workflows/
│   └── check-prices.yml   NEW: runs ./check-prices.sh on pushes and PRs
├── CHANGELOG.md
├── check-prices.sh
├── CONTRIBUTING.md
├── menu.md
├── prices.csv             plantain 600
└── README.md
```

Remotes: `origin` = GitHub (with a ruleset on `main`), `local` = the folder from lesson 09.

---

## Check your understanding
<!-- bite: 64118f9e-7fd1-48cc-a578-fbb9d08071f3 -->

Try each one before you open the answer.

1. <!-- q: mcq id="61c8d8a8" -->
   Your release job uses `actions/checkout@v4` with no options, and `git describe --tags` fails to find any tag. Why?

   - [ ] Tags can't be read inside CI
   - [x] The default checkout is a shallow clone of one commit, so the history and tags aren't there
   - [ ] `git describe` only works on Windows runners
   - [ ] The job needs admin rights

   <details><summary>Answer</summary>

   The default is `fetch-depth: 1`. Set `fetch-depth: 0` to get the full history, which version and changelog tools need.

   </details>

2. <!-- q: exact id="4540282f" answer="[skip ci]" accept="[ci skip]|[no ci]|[skip actions]" -->
   A CI job bumps the version and pushes a commit back to the repository. What do you put in that commit's message so it doesn't start CI again and loop forever?

   <details><summary>Answer</summary>

   `[skip ci]`. GitHub also accepts `[ci skip]`, `[no ci]` and `[skip actions]`.

   </details>

3. <!-- q: mcq id="3488574c" -->
   The `.github/CODEOWNERS` file contains `/src/payments/  @org/payments-team`. What happens when a pull request changes `src/payments/refund.ts`?

   - [ ] The pull request is blocked forever
   - [x] The payments team is automatically requested as reviewers
   - [ ] Only the payments team can open pull requests
   - [ ] The file is ignored by CI

   <details><summary>Answer</summary>

   The payments team is asked to review. With "Require review from Code Owners" turned on, their approval is also needed before merging.

   </details>

4. <!-- q: mcq id="3fcd521f" -->
   Which branch protection setting forces every change to `main` to arrive by squash or rebase, with no merge commits?

   - [ ] Require signed commits
   - [x] Require linear history
   - [ ] Require conversation resolution
   - [ ] Dismiss stale approvals

   <details><summary>Answer</summary>

   Require linear history. A merge commit would add a second line to the graph, so it is refused.

   </details>

5. <!-- q: open id="d3babc29" -->
   Why turn on "Dismiss stale pull request approvals when new commits are pushed"?

   <details><summary>Answer</summary>

   Without it, someone could get an approval and then push new, unreviewed commits, and the old approval would still let them merge. Dismissing stale approvals means the approval always covers the code that actually gets merged.

   </details>

6. <!-- q: exact id="d9675b45" answer="400" -->
   According to the lesson, a good pull request should ideally be smaller than how many lines of diff?

   <details><summary>Answer</summary>

   400. Small pull requests get reviewed properly; huge ones get skimmed.

   </details>

## Before moving on
<!-- bite: e43009ed-23ab-4fd8-bc6d-e15f0129a44c -->

GitHub adds rules on top of Git: pull requests, required checks and protected branches. The check is your own script; GitHub only decides that `main` won't take a change until it passes.

**Next:** [[git/16-the-github-cli|The GitHub CLI (gh)]]. You opened that pull request by clicking around the website. Next you do the whole loop, from branch to merged pull request to release, without leaving the terminal.

## Related
<!-- bite: 27687957-74ac-4fcb-9563-b13e3362cdaf -->

- [[devops/05-ci-cd/02-ci-cd-tools|CI/CD Tools]] — GitHub Actions dissected via this vault's own deploy pipeline
- [[git/16-the-github-cli|The GitHub CLI]] — every rule on this page, driven from the terminal
- [[devops/05-ci-cd/index|DevOps → CI/CD]] — GitHub Actions itself, in depth, across 10 notes
- [[git/14-branching-strategies|Branching Strategies]] — what the protection rules are protecting
- [[git/12-tags-and-versioning|Tags and Versioning]] — releases cut from CI
- [[git/index|Git course map]]

## About this lesson
<!-- bite: d5d21ad1-0acb-42df-965f-1db675b4564d -->

- **Not run yet:** the steps haven't been run, so the outputs here are what Git should print, not what it printed. Listed in labs/README.md, "Labs not run yet".

**Level:** Intermediate. **Covers:** The layer above Git itself: branch protection, CODEOWNERS, rulesets, pull request practice — and how a CI system interacts with your repository once those rules exist. **Position:** Lesson 15 of 18, step 14 of the practice repository. Needs a GitHub account.
