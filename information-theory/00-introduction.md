---
id: a95fe937-995a-4592-974a-21767b5958d4
---

# Introduction to Information Theory

Information theory is the mathematics of measuring information: how much a message really tells you, how small it can be squeezed, and how fast it can be sent through a noisy line without errors.

## Before you start
<!-- bite: 13dc7fdc-e81c-4d7b-b843-a4fbcc85e1a5 -->

The index asks for [[mathematics/01-core/01-numbers/03-indices-and-logarithms/01-indices-and-logarithms|logarithms]] and basic [[mathematics/05-probability-statistics/index|probability]]. It directs readers to take the first two notes in order, then treat the next four as separate applications in any order, with the final note bringing them together. No other subject is needed to begin.

After this introduction you will be able to:

1. say, in your own words, what information is measured by, separate from what a message means;
2. name the two foundation lessons and the four applications that follow them;
3. explain why this orientation page teaches no part of the measuring itself.

## Think of it like this
<!-- bite: 3d5a00f4-8bc9-459b-bb4f-1e303ede1ac2 -->

Think of waiting for news from a friend. A message saying exactly what you already expected tells you almost nothing new, while a message saying the opposite of what you expected changes what you know a great deal. The surprise in the news, not its importance to you, is what gets measured here.

**Where the analogy stops working.** Surprise in ordinary speech mixes meaning, emotion and relevance. This subject deliberately leaves meaning aside: the measure depends on how likely outcomes were, so the same surprising result can be counted whether the message is about weather, a signal or a stored file.

## What information theory is
<!-- bite: 87cdb789-1709-42e1-8dc8-e6b09e3badc3 -->

The index gives the central idea as information is surprise, turned into a number measured in bits. That one measure governs ranges that look unrelated: the smallest size a file can be squeezed to, the top speed of a noisy connection, error-correcting codes that let damaged stored data still be read, password strength, and the loss that almost every artificial intelligence model is trained to reduce.

This introduction is orientation only. It does not teach what information is; that is the first lesson. Here the aim is to show why one measure of surprise has limits to teach about compression, prediction, channels and codes.

## What you'll learn in this subject
<!-- bite: 785c0c46-1a20-4194-b621-c4ec478bedad -->

The two foundations, in order, are **What Information Is**, covering surprise, the bit and entropy, and **Joint, Conditional and Mutual Information**, measuring how much one thing tells you about another.

Four separate applications follow, readable in any order: **Source Coding and Compression** for the hard limit on squeezing data, **Cross-Entropy and KL Divergence** for why models are trained as they are, **Channel Capacity and Noise** for the top speed of a noisy connection, and **Error-Correcting Codes** for finding and fixing mistakes with a little extra data.

The route closes with **Where It Shows Up**, gathering the same measure across fields, and the index lists practice exercises and solutions after the notes.

## Check your understanding
<!-- bite: b36b2d0a-4d9f-4803-8a41-5439feabf322 -->

Try each one before you open the answer.

1. <!-- q: mcq id="9ef1596b" -->
   In this subject's central framing, information is best described as what?

   - [x] Surprise: how much a message tells you beyond what you expected
   - [ ] The importance or meaning of a message to its reader
   - [ ] The number of characters in a message
   - [ ] Whatever remains after a file is compressed

   <details><summary>Answer</summary>

   The first answer. The subject measures surprise from how likely outcomes were, deliberately apart from meaning, and measures it in bits.

   </details>

2. <!-- q: open id="8e9e5aa1" -->
   In your own words, why can one measure set limits on both compression and channel speed?

   <details><summary>Answer</summary>

   Model answer: both are governed by how much information a source or channel carries. Below the relevant limit, data can be squeezed no further without loss, and messages can be sent through noise almost error-free; above it, they cannot.

   </details>

3. <!-- q: gap id="c6d80f94" answers="entropy" -->
   The average surprise of a source, measured in bits, is its ___.

   <details><summary>Answer</summary>

   Entropy. It is the expected surprise of a source, and the minimum average bits needed to encode its values with the best possible code.

   </details>

## Before moving on
<!-- bite: dbe46fbe-1467-4787-a164-9ccb9645c1bd -->

Done when you can summarise information theory in your own words as the mathematics of surprise with limits on squeezing and sending, and can name the two foundations and four applications in the route.

**Next:** [[information-theory/01-what-information-is|What Information Is]]. That lesson builds the measure itself; this introduction only showed what the measure will be used for.

## Related
<!-- bite: 4e1e0cf6-e760-4361-acc6-d6aa6c42ea14 -->

- [[information-theory/index|Information Theory index]]
- [[information-theory/01-what-information-is|What Information Is]]

## About this lesson
<!-- bite: 5630cc65-94fd-4965-a4f5-a44bd5e3cc1c -->

**Level:** introductory orientation. **Covers:** what the subject is about, its central idea of information as surprise, and its route from two foundations through four applications to a gathering lesson. Orientation only; it teaches no first topic.

**Sources:** the subject index for the definition, prerequisites, reading order, route and practice material, and the first lesson's title and place at the head of the foundations.
