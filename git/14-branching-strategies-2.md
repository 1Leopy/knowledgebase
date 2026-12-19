---
id: eb021e24-7fea-437e-9eca-ea09fb6ccd74
---

# Branching Strategies 2: GitFlow, Trunk-Based and Choosing

**GitFlow and trunk-based development are the strategies at the two ends: GitFlow adds long-lived branches for scheduled releases, and trunk-based development merges into `main` within a day.**

## Before you start
<!-- bite: 9155ce5d-0a7a-4cd6-9b36-e7eb7336f60c -->

You need [[git/14-branching-strategies-1|Branching Strategies 1]] done: `CONTRIBUTING.md` on `main`, suya priced, and only `main` on the remote.

After this lesson you will be able to:

- say what a release and a hotfix look like under GitFlow;
- explain how trunk-based development ships work that isn't finished;
- choose the lightest strategy that fits how often a team ships.

## What GitFlow and trunk-based development are
<!-- bite: a655dba5-e486-46ab-9222-ec2e66cafef1 -->

Part 1 gave the menu GitHub Flow: one `main` that is always ready to serve, and short branches merged and deleted. But what about a team that ships a phone app once every six weeks, or one that ships fifty times a day?

Those teams choose differently. GitFlow adds `develop`, release and hotfix branches, so a version can be prepared and patched on a schedule. Trunk-based development goes the other way: branches live less than a day, and unfinished work hides behind feature flags. This lesson walks through both, then sets all four strategies side by side.

## Think of it like this
<!-- bite: 3956394a-a130-41c3-a0dd-f78f4fc8a14c -->

Think of two kitchens. A wedding caterer plans the menu weeks ahead, tests it, and serves it on one fixed day; a fix after the wedding is a separate job. A roadside buka cooks small pots all day and changes the soup the moment it needs salt. GitFlow is the caterer; trunk-based development is the buka.

**Where the analogy stops working.** A buka can't hide a half-cooked pot from its customers. Trunk-based development can, with a feature flag that keeps unfinished code switched off.

## Where we stopped
<!-- bite: 91a99670-cca1-4472-bc04-17901dac443e -->

`mama-put-menu` follows GitHub Flow, written down in `CONTRIBUTING.md`. Suya has its price, and `main` is the only branch on the remote. This lesson's step is on paper, so the repository doesn't change.

## Terms used in GitFlow and trunk-based development
<!-- bite: d79c9791-a0fe-493f-a876-97a97e16ff4d -->

1. **GitFlow**: The strategy for scheduled releases, with `main` for tagged releases, a `develop` branch for integration, and feature, release and hotfix branches off them.
2. **Feature flag**: A switch in code that hides unfinished work from users. It lets incomplete features merge small and often without being seen.
3. **Hotfix branch**: A short branch for an urgent fix to a released version, made from `main`, then merged back so the fix reaches the release and the next one.

## GitFlow — structured release management
<!-- bite: 710cf6e0-b1ec-4cc6-850d-07b2a018a634 -->

For products with scheduled release cycles — mobile apps, versioned APIs, enterprise software shipped to customers.

**Best for:** Mobile apps (App Store review cycles), versioned SDKs/libraries, enterprise software, teams maintaining multiple live versions.

## GitFlow — structured release management: the branch structure
<!-- bite: 80974417-15f1-48e0-81fb-dd550989e70b -->

This is the branch structure: `main` holds tagged releases only, `develop` collects finished work, and feature, release and hotfix branches come and go.

```text
main ─────────────────────────────────────────────────────→ (tagged releases only)
   │                                                    │
   └─ develop ──────────────────────────────────────→  │
          │                    │                    │   │
          └─ feature/auth      └─ feature/payments  │   │
                   │                 │              │   │
                   └─ merge develop  └─ merge        │   │
                             │                      │   │
                             └─ release/2.0 ─────────┘   │
                                      │               │   │
                                 bugfix only      merge  │
                                                 main+   │
                                                 develop  │
                                                          │
                                                hotfix/2.0.1
                                                     │
                                              merge main+develop
```

## GitFlow — structured release management: feature branch commands
<!-- bite: a75358ad-3660-423b-aa84-970d7e32aa21 -->

Each branch type has its own commands. A feature branch starts from `develop` and merges back into it.

```bash
# Feature branch
git checkout develop
git checkout -b feature/payment-integration
# work, commit...
git checkout develop && git merge --no-ff feature/payment-integration
git branch -d feature/payment-integration
```

## GitFlow — structured release management: release branch commands
<!-- bite: 836aada9-bf68-4f43-995a-9367ffa66dce -->

A release branch starts from `develop`, takes only bug fixes, then merges into both `main` and `develop`.

```bash
# Release branch (when develop is ready to release)
git checkout develop
git checkout -b release/2.0.0
# Only bug fixes here — no new features
git commit -m "fix: resolve edge case in payment flow"
git commit -m "chore(release): bump version to 2.0.0"

# Finish the release
git checkout main && git merge --no-ff release/2.0.0
git tag -a v2.0.0 -m "Release 2.0.0"
git checkout develop && git merge --no-ff release/2.0.0
git branch -d release/2.0.0
```

## GitFlow — structured release management: hotfix commands
<!-- bite: fd7bff06-f8dc-47de-ada5-dbb914a150c9 -->

A hotfix branch starts from `main` for an urgent production bug, then merges into both `main` and `develop`.

```bash
# Hotfix (urgent production bug)
git checkout main
git checkout -b hotfix/2.0.1
git commit -m "fix: resolve critical XSS vulnerability"

# Finish the hotfix
git checkout main && git merge --no-ff hotfix/2.0.1
git tag -a v2.0.1 -m "Hotfix 2.0.1"
git checkout develop && git merge --no-ff hotfix/2.0.1
git branch -d hotfix/2.0.1
```

## GitFlow — structured release management: the git-flow CLI
<!-- bite: d7283ccb-fecf-4299-91ac-6dc8015861b1 -->

The git-flow CLI automates all of the above.

```bash
# Install
brew install git-flow-avh   # macOS
sudo apt install git-flow   # Ubuntu

# Initialise in a repo
git flow init   # accepts all defaults with -d

# Feature
git flow feature start user-auth
git flow feature finish user-auth   # merges to develop, deletes branch

# Release
git flow release start 2.0.0
git flow release finish 2.0.0   # merges to main+develop, tags, deletes

# Hotfix
git flow hotfix start 2.0.1
git flow hotfix finish 2.0.1
```

## Trunk-based development — maximum velocity
<!-- bite: eee3b5fa-02e9-4743-b5f9-a25c2c7b9968 -->

Developers commit directly to `main` or via branches that live less than one day. No long-running branches. Feature flags control what users see.

```text
main ─────────────────────────────────────────────→
  c1 c2 c3       c6 c7       c10 c11 c12
         │            │
         c4 c5─merge  c8 c9─merge
        (< 1 day)    (< 1 day)
```

## Trunk-based development — maximum velocity: key disciplines
<!-- bite: 382905b2-d995-468a-9694-c5b239c85938 -->

These are the key disciplines, as commands and code.

```bash
# Never let a branch live more than a day
# If it's going to take longer → use a feature flag

# Commit directly to main for small changes
git checkout main && git pull
# make a small change
git commit -m "fix: correct typo in error message"
git push

# For slightly larger work: short-lived branch
git checkout -b fix/auth-null-pointer
git commit -m "fix(auth): handle null user in middleware"
git push -u origin fix/auth-null-pointer
# Open PR, get fast review (hours, not days), merge same day

# Feature flags in code
if (featureFlags.isEnabled('new-checkout-v2', userId)) {
  return newCheckoutFlow();
}
return legacyCheckout();
```

## Trunk-based development — maximum velocity: what makes it work
<!-- bite: b03bcf74-55af-4ca6-950e-6b23746fbb06 -->

Five things make trunk-based work:

- CI runs in < 10 minutes — slow CI blocks everyone
- High test coverage — need confidence that `main` always works
- Feature flags — incomplete features are hidden, not branched
- Small, frequent commits — easier to review, less risk
- On-call culture — whoever breaks main fixes it immediately

**Best for:** Google-scale teams, companies with strong CI/CD infrastructure, teams that ship dozens of times per day. Hard to adopt without existing test coverage and feature flag infrastructure.

## Choosing a strategy
<!-- bite: faf3680b-bffe-40e8-b2a8-0257049c2ef9 -->

```text
Small team (1-5 people), continuous deployment?
  → GitHub Flow

Large team, scheduled quarterly releases, multiple versions in production?
  → GitFlow

Elite team, extreme CI/CD, strong test coverage, feature flags?
  → Trunk-based development

Open source, or contributors without write access?
  → Forking workflow

Most teams at most companies?
  → GitHub Flow
```

The honest summary: GitHub Flow is the right default and the other three are answers to specific constraints. Adopt GitFlow because you genuinely ship versioned releases, not because it looks rigorous — its overhead is real and most teams that adopt it end up working around it.

## Seeing GitHub flow and GitFlow side by side
<!-- bite: dd9639f4-2fd5-4a47-b4a8-81b518cd73b3 -->

GitHub Flow from part 1 and GitFlow from this lesson, one choice each:

![Two boxes side by side, GitHub Flow with one always deployable main and short feature branches merged by pull request, and GitFlow with main holding tagged releases only plus develop, feature, release and hotfix lanes, both pointing at picking the lightest fit for how often you ship.](images/git-branching-strategies.svg)

## Step 1: the same release under GitFlow
<!-- bite: da36afe1-9301-4396-946b-b97f89ee21e0 -->

On paper, write the branches GitFlow would need to ship `v0.3.0` with suya's price, and then to fix a wrong price in `v0.3.0` after it's out. Then check.

<details><summary>Answer</summary>

`feat/price-suya` branches from `develop` and merges back into `develop`. `release/0.3.0` branches from `develop`, gets only fixes, then merges into `main` (tagged `v0.3.0`) and back into `develop`. The wrong price is a `hotfix/0.3.1` from `main`, merged into `main` (tagged `v0.3.1`) and into `develop`. Five branches where GitHub Flow used one, which is why it's too much for a menu.

</details>

**Done when:** your branches and merges match.

## Your repo so far
<!-- bite: 65eec7fa-eddc-490b-803f-151e2911fbfd -->

No change to `mama-put-menu` in this lesson: the GitFlow release was on paper.

---

## Check your understanding
<!-- bite: c71540c3-67ac-4801-8b7f-8c6d572293a1 -->

Try each one before you open the answer.

1. <!-- q: mcq id="ba3c1c12" -->
   A company ships a mobile app through App Store review every six weeks and has to support two released versions at once. Which strategy was designed for this?

   - [ ] GitHub Flow
   - [x] GitFlow
   - [ ] Trunk-based development
   - [ ] Forking workflow

   <details><summary>Answer</summary>

   GitFlow. Its `develop`, `release/*` and `hotfix/*` branches exist for scheduled, versioned releases. Its overhead is real, so only adopt it when you truly ship that way.

   </details>

2. <!-- q: mcq id="670c9d27" -->
   In GitFlow, a hotfix branch `hotfix/2.0.1` is finished. Where is it merged?

   - [ ] Into `main` only
   - [ ] Into `develop` only
   - [x] Into both `main` and `develop`
   - [ ] Into the current release branch only

   <details><summary>Answer</summary>

   Both. `main` gets the fix and the `v2.0.1` tag; `develop` gets it so the bug doesn't come back in the next release.

   </details>

3. <!-- q: open id="0b45bc42" -->
   In trunk-based development, branches live less than a day. How does a team ship a feature that takes three weeks to build?

   <details><summary>Answer</summary>

   With a feature flag. The unfinished code is merged into `main` in small pieces every day, but hidden behind a check such as `if featureFlags.isEnabled('new-checkout-v2')`. Users don't see it until the flag is turned on. The incomplete feature is hidden, not kept on a branch.

   </details>

4. <!-- q: mcq id="b6e0d4a8" -->
   A team wants to try trunk-based development. Which of these does it need most?

   - [ ] A `develop` branch for integration
   - [x] A CI pipeline that runs in minutes, with tests they trust
   - [ ] Release branches for every version
   - [ ] Weekly merge days

   <details><summary>Answer</summary>

   Fast, trustworthy CI. Everyone merges into `main` every day, so slow or flaky checks block the whole team, and weak tests let broken code straight into `main`.

   </details>

## Before moving on
<!-- bite: 5b7ed25d-6995-46ac-a8a4-1e0d24cd3658 -->

A branching strategy is a team's agreement about how work reaches `main`. Pick the lightest one that fits how often you ship, write it down, and the branch names follow from it.

**Next:** [[git/15-github-and-ci-1|GitHub and CI 1]]. `CONTRIBUTING.md` says "run the checker", but nothing makes anyone do it. Next you put the menu on GitHub, learn the rules it can put on `main`, and have the check run on every change.

## Related
<!-- bite: c1fba4f2-f7b6-4c84-8f0d-22d23d6487df -->

- [[git/14-branching-strategies-1|Branching Strategies 1]] — GitHub Flow, forks and branch names
- [[devops/05-ci-cd/01-ci-cd-concepts|CI/CD Concepts]] — trunk-based development assumes a fast, trustworthy pipeline
- [[git/12-tags-and-versioning-2|Tags and Versioning 2]] — the version numbers GitFlow's release branches carry
- [[git/index|Git course map]]

## About this lesson
<!-- bite: 7376cf51-31b3-4d88-9a05-76b74a1557ef -->

- **Not run yet:** the steps haven't been run, so the outputs here are what Git should print, not what it printed. Listed in labs/README.md, "Labs not run yet".

**Level:** Intermediate. **Covers:** GitFlow and trunk-based development, what each optimises for, and choosing between all four strategies. Part 2 of 2 on branching strategies. **Position:** Lesson 14 of 19, part 2; its step is on paper, so the practice repository doesn't change.
