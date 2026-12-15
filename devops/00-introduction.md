---
id: a02a03cc-5f5b-44a2-87a0-7d39b9e8e161
---

# Introduction to DevOps

**DevOps is everything involved in getting code off a developer's laptop and running reliably on servers for real users, and keeping it running.**

This short lesson is only a map. It says who does that work and what route this subject takes from physical machines to working at larger scale. Nothing is deployed and no server is touched here. Writing an app is only half the job.

## Before you start
<!-- bite: 6add417e-87a2-4882-bc8c-d45112a7a130 -->

The index asks for basic programming from [[programming-fundamentals/index|Programming Fundamentals]] and for [[git/index|Git]], because every change starts in a repository. Knowing [[networking/index|Networking]] and [[os/index|Operating Systems]] makes everything here easier, because the theory behind putting a site on a server and what happens underneath system commands both sit below this subject.

After this lesson you will be able to:

- say in your own words what DevOps covers, beyond writing code;
- name the three movements of the route: the basics, shipping changes safely, and working at larger scale;
- explain why the physical layer comes first, before any command is typed;
- say what the subject expects you to automate, protect, and observe, in one sentence each.

Read in index order: networking comes early, and many-machines material comes late because it builds on everything else.

## Think of it like this
<!-- bite: ba2146f8-97eb-4669-b91a-606b2e906987 -->

Think of a playwright who assumed the performance ended when the script was handed over. In the old arrangement, writers wrote and a separate crew staged the play, ran the lights, and dealt with every failure in front of a live audience. DevOps joins those roles: the people who build the software also care about shipping it, running it, and hearing about trouble first, and they automate as much of that work as they can.

Where the analogy stops working: a server must stay up, restart after failures, and accept new versions while in use. Automation, monitoring, and safe release carry the joined roles into a working habit.

## What DevOps is
<!-- bite: cfb4debd-39cf-4a8f-9ed0-be9cb34e6dd0 -->

DevOps is the joined discipline of building software and operating it for real users. Its tools in this subject include the operating system most servers run, a way of packaging an app with everything it needs so it runs the same everywhere, rented servers instead of bought ones, and automatic testing and releasing of every change. None of those tools is the point on its own. Automate anything you would otherwise do by hand twice, keep passwords and keys out of version control, and set up the ability to see a live app before you need to fix it: those habits are the point, and the tools are how the route teaches them.

The subject also insists on the layer underneath the abstractions. The cloud is still physical machines in physical buildings, and knowing the constraint tells you where a rented abstraction leaks. Describing servers in code means they can be rebuilt automatically rather than recreated from memory.

## What you'll learn in this subject
<!-- bite: 30661ede-55f5-487a-8c1b-5d0c017b606d -->

The route, in the order the index presents it:

1. **The Physical Layer** — the real machines, buildings, and cables under the cloud, and how one physical computer is split into many virtual ones.
2. **Linux** — command line, files, users, services, and remote login.
3. **Networking and Web Servers** — domain names, encrypted web traffic, and the program that sits in front of your app and passes requests to it.
4. **Docker** — packaging an app with everything it needs into a container.
5. **Deploying to a Server** — a real app on a rented server, using everything above.
6. **CI/CD** — automatically testing every change and releasing it.
7. **Secret Management** — keeping passwords and keys out of your code and out of version control.
8. **Observability** — seeing what a live app is doing through measures, logs, and traces, and deciding when to alert someone.
9. **Cloud** — what the major cloud providers offer, and how to choose between their services.
10. **Infrastructure as Code** — describing servers and their setup in files, so they can be created and changed automatically.
11. **Orchestration and Kubernetes** — running many containers across many machines, and restarting or moving them automatically.
12. **Delivery and Advanced Topics** — releasing by updating a repository, storing build outputs, and service meshes.
13. **SRE and Platform Engineering** — the ways of working rather than the tools: sharing on-call duty, cutting repetitive work, and building internal platforms for other developers.

This introduction routes only those index lessons, not reference files elsewhere in this folder.

## Check your understanding
<!-- bite: 5188b9a2-4222-429b-b33e-6adebe6c4f49 -->

Try each one before you open the answer.

1. <!-- q: mcq id="b881d69d" -->
   Why does a container matter to the motto of this subject, in one line?
   - [x] A container runs the same on a laptop and on the server, ending works-on-my-machine failures
   - [ ] A container replaces the need to test any change before release
   - [ ] A container makes secrets safe to store inside version control

   <details><summary>Answer</summary>

   The same packaged app runs the same everywhere. That removes a whole class of environment differences, while testing, secrets, and monitoring remain separate duties.

   </details>

2. <!-- q: open id="96910f31" -->
   In your own words, why does the route begin with physical machines rather than with commands?

   <details><summary>Answer</summary>

   Model answer: every abstraction above, from a container to a rented instance type, is an agreement over a physical constraint. Knowing the machine, the building, and the wiring first tells you where those abstractions leak, instead of treating rented words as magic.

   </details>

3. <!-- q: gap id="375b76d1" answers="automate" -->
   The subject's first habit is to ___ anything you would otherwise do by hand twice.

   <details><summary>Answer</summary>

   Automate. Manual steps get forgotten or done differently each time, so repeated operational work belongs in a script or pipeline.

   </details>

## Before moving on
<!-- bite: c41a6404-b013-46b5-98d6-4a696f097f7a -->

Done when you can summarise in your own words, without looking: what DevOps covers beyond writing code, the three movements of the route, why it starts underneath the cloud, and the habits of automating, protecting secrets, and observing a live app.

**Next:** [[devops/00-the-physical-layer/01-servers-and-what-makes-them-servers|Servers, and What Actually Makes Them Servers]]. It begins at the bottom: a server is the same parts as a laptop, specified to serve other machines and to stay up.

## Related
<!-- bite: e1714654-19ad-4956-9aeb-ad09d3196f6d -->

- [[devops/index|DevOps]] — the subject index, with the full lesson order grouped into its three movements, and its practice material.
- [[devops/00-the-physical-layer/01-servers-and-what-makes-them-servers|Servers, and What Actually Makes Them Servers]] — the first lesson of the opening section: what makes a computer a server.

## About this lesson
<!-- bite: d16d7862-b5d8-4d33-8f51-650b6b80258e -->

**Level:** Beginner. **Covers:** Orientation only: what DevOps is, why building and operating were joined, and the thirteen-lesson route from the physical layer to platform ways of working. It routes only the lessons the index lists, not the reference files kept in this folder. Nothing is deployed and no server is touched here. **Sources:** the DevOps subject index and the first lesson of its opening section, Servers, and What Actually Makes Them Servers.
