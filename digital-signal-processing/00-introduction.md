---
id: 34621732-3b29-43bb-a097-1f06588cd8a0
---

# Introduction to Digital Signal Processing

Digital signal processing is turning real-world signals such as sound, radio waves and sensor readings into numbers, then using mathematics to clean them up, analyse them or change them.

## Before you start
<!-- bite: aa4f2cfe-542b-4e99-95b1-2b6fed737e5f -->

The subject index asks for some [[mathematics/03-geometry-trigonometry/index|trigonometry]], especially sine waves, and basic programming in [[languages/06-python/index|Python]]; complex numbers help for later notes. The first five notes are the core and should be read in order, with the later notes applying the core.

After this introduction you will be able to:

1. say, in your own words, what a signal is and what processing it means once it has become numbers;
2. name the two ideas the index calls the keys to the whole subject;
3. describe the route from signals and sampling to practice, without treating this page as a lesson in any of it.

## Think of it like this
<!-- bite: e3beaf5c-89b4-4337-8547-9a26672d3da1 -->

Think of listening to a choir. The combined sound you hear is a mixture of individual notes, and you can pick out one voice or notice a harsh high note hiding in the blend. Much of signal processing is a disciplined version of that listening: take a mixed signal apart, keep what you want, and remove what you do not.

**Where the analogy stops working.** A listener hears the choir as it happens, but a computer holds measurements taken at chosen moments. Those measurements must be frequent enough to represent the original faithfully, and the same mathematics must work for sound, radio, sensor readings and pictures alike, not just music.

## What digital signal processing is
<!-- bite: 5db2c0d9-b00a-414c-a3ae-2acc6040c82b -->

The index defines the subject as turning sound, radio waves and sensor readings into numbers, then using mathematics to clean, analyse or change them. A microphone signal measured thousands of times a second becomes a list of numbers; processing that list is what removes background noise, compresses sound for sending, and decodes what arrives. The same ideas run in music applications, noise-cancelling headphones, wireless links, medical scanners and the image-recognition layers of artificial intelligence models.

The index names two unlocking ideas: any signal can be described as a mix of simple waves at different frequencies, and convolution is how a sliding comparison acts as a filter. This introduction is orientation only and teaches neither idea; the first lesson defines signals and systems, and the rest builds from there.

## What you'll learn in this subject
<!-- bite: 1ceba9f8-a95f-424f-9697-3fc70c808af5 -->

The core five, read in order, are **Signals and Systems**, **Sampling and Aliasing**, **The Frequency Domain**, **The FFT**, and **Convolution and LTI Systems**. The FFT is the fast method for breaking a signal into its frequencies, and the last of the five is written in the index in full as convolution with linear time-invariant systems, kept here in the words of its title.

The applying notes that follow are **Spectral Analysis** for measuring frequencies in real recordings, **Digital Filters** for keeping some frequencies and removing others, **Modulation and SDR** for data carried on radio waves with software-defined radio, and **DSP in Practice** for tools and everyday uses. The index also lists practice exercises, solutions and projects after the nine notes.

## Check your understanding
<!-- bite: 66d1da21-398d-4143-bf67-acf7ac6d66e1 -->

Try each one before you open the answer.

1. <!-- q: mcq id="efd13b88" -->
   What is digital signal processing, as this subject introduces it?

   - [x] Turning real-world signals into numbers, then cleaning, analysing or changing them with mathematics
   - [ ] Sending every signal without ever measuring it
   - [ ] Only removing noise from music recordings
   - [ ] Replacing all radio hardware with ordinary telephones

   <details><summary>Answer</summary>

   The first answer. Once a signal is numbers, the same mathematical ideas can clean it, analyse it or change it for sound, radio, sensors and pictures.

   </details>

2. <!-- q: open id="6fe34f9b" -->
   In your own words, why does describing a signal as a mix of simple waves help?

   <details><summary>Answer</summary>

   Model answer: it separates a tangled signal into components at different frequencies, so removing noise or keeping a wanted part can mean acting on chosen frequencies instead of the whole mixture at once.

   </details>

3. <!-- q: gap id="f28d35c1" answers="frequencies" -->
   Any signal can be described as a mix of simple waves at different ___.

   <details><summary>Answer</summary>

   Frequencies. That description is one of the two ideas the index says unlock the whole subject; the other is convolution.

   </details>

## Before moving on
<!-- bite: 26060e66-5fb0-4071-bdd7-67ad84d34148 -->

Done when you can summarise the subject in your own words as mathematics done on signals turned into numbers, and can name the five core lessons and the applying lessons that follow them.

**Next:** [[digital-signal-processing/01-signals-and-systems|Signals and Systems]]. That lesson defines signal and system properly; this introduction only pointed at the whole subject.

## Related
<!-- bite: b57d6d9d-a257-4a56-9499-48ebff982c72 -->

- [[digital-signal-processing/index|Digital Signal Processing index]]
- [[digital-signal-processing/01-signals-and-systems|Signals and Systems]]

## About this lesson
<!-- bite: eba3e836-a172-4972-8766-f02774a76bbb -->

**Level:** introductory orientation. **Covers:** what the subject is about, its two unlocking ideas as named in the index, and its route from core ideas to applying them. Orientation only; it teaches no first topic.

**Sources:** the subject index for the definition, prerequisites, route and practice material, and the first lesson's title and place at the head of the core.
