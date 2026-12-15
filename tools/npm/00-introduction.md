---
id: 7c5d26e3-97fd-4cd7-b540-27fec57e5959
---

# Introduction to npm

npm is JavaScript's package manager, and this subject is about the settings underneath it: where packages are downloaded from, and how you prove you are allowed to have them.

## Before you start
<!-- bite: 839c1cd0-b183-4a20-981d-6d142a752285 -->

Nothing needs installing for this introduction, and no package commands run in it. The two lessons assume you can use npm at the everyday level, you know what an environment variable is and how to set one for a single command (see [[devops/01-linux/10-environment-variables|Environment Variables]]), and you know the difference between a web address's host and its path, since registries are addressed that way.

After this introduction you will be able to say what this subject covers instead of everyday use, explain in outline where a package name resolves and where the secret stays, and name the two lessons in order.

## Think of it like this
<!-- bite: 5f126cd5-7e5e-425c-ab44-4f4a565a7887 -->

Think of a busy mail-sorting office. A package name says what is wanted, but not which depot holds it, so each parcel is collected from a depot — a registry — chosen by standing instructions pinned up in the office. Instructions come in layers and merge line by line, and different kinds of parcels can route to different depots. The staff badge for a guarded depot is never pinned to the wall with the instructions: the note names where the badge is kept, and the badge stays in the environment, out of the shared file.

The analogy stops at the counter. A missing badge gets you turned away with an explanation. Here an unset variable raises no error; its placeholder text is silently used as the badge, and the failure looks like a permissions problem.

## What npm is
<!-- bite: dc33d9ba-6c29-477b-b54c-d561119091fa -->

npm downloads a project's packages from servers called registries. The everyday command needs no teaching, so this subject skips it and covers the configuration layer underneath — invisible until a project pulls from a private registry, and then most of the problem.

That layer is a settings file in several copies — machine-wide, per user and per project — merging per setting with a defined order for which copy wins. Different package scopes can route to different registries in one project. And because the project file is normally committed, it names an environment variable for any credential instead of containing one.

The rule the subject hangs on: configuration belongs in the repository, credentials belong in the environment.

## What you'll learn in this subject
<!-- bite: 14aed134-2925-4ca3-aea6-5d78dd1ed4e6 -->

Two lessons, in order:

1. [[tools/npm/01-registries-and-the-npmrc-file|Registries and the `.npmrc` File]] — what a registry is, which settings file wins when several exist, what counts as the project, routing scopes to several servers, and making the settings file safe to commit.
2. [[tools/npm/02-authentication-and-private-packages|Authentication and Private Packages]] — where tokens should live, the common causes of an access refusal in check order, private package hosts, publishing safely, keeping credentials out of build layers, and dependencies taken from a Git address.

By the end you will have a registry setup of your own: a committed settings file routing each scope to its server and naming the variable that holds its token, with no secret in the file — the same file working on a laptop and in an automated build.

## Check your understanding
<!-- bite: b0a35766-adaf-4d29-9114-e0441caf4ae3 -->

Try each one before you open the answer.

1. <!-- q: mcq id="215838a6" -->
   According to this subject's central rule, where does each thing belong?

   - [x] Configuration in the repository; credentials in the environment
   - [ ] Configuration in the environment; credentials in the repository
   - [ ] Both in the repository, so a cloned project just works
   - [ ] Both in the environment, so nothing is ever committed

   <details><summary>Answer</summary>

   Configuration in the repository, credentials in the environment. The file names the variable; the environment supplies the value.

   </details>

2. <!-- q: open id="5c246bc7" -->
   In your own words, why can a project settings file be committed without leaking anything?

   <details><summary>Answer</summary>

   Model answer: addresses and scope mappings are not secret. The one line touching a secret names an environment variable, expanded when the file is read — the secret itself never appears.

   </details>

3. <!-- q: gap id="25ec6220" answers="registry" -->
   A package name is not a location; npm resolves it against a server called a ___ .

   <details><summary>Answer</summary>

   Registry — the public one by default, or another one a settings file routes to.

   </details>

## Before moving on
<!-- bite: be06d2da-45f6-4ae6-a256-9c93b786e771 -->

Done when you can summarise this subject in your own words: what a package name resolves against, what the settings files decide, where credentials live, and the two lessons in order.

**Next:** [[tools/npm/01-registries-and-the-npmrc-file|Registries and the `.npmrc` File]] — where packages come from, and which settings file wins.

## Related
<!-- bite: a0d3b3c1-88fa-43d2-bd19-4745e1cb50d0 -->

- [[tools/index|Tools]] — the parent section.
- [[tools/npm/01-registries-and-the-npmrc-file|Registries and the `.npmrc` File]] — lesson 01, where packages come from.
- [[tools/npm/index|npm]] — the subject index, including its common refusal codes.

## About this lesson
<!-- bite: 67685bd7-85fb-4fe0-a670-d74cdee2855d -->

- **Level:** intermediate orientation. It covers what npm is, the settings layer this subject teaches, and the route; it installs nothing.
- **Sources:** the [[tools/npm/index|npm subject index]] and lesson 01. Read this first, then lesson 01.
