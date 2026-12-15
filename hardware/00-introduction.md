---
id: d3e5e451-308b-4946-af08-6481793da9d5
---

# Introduction to Hardware

Hardware here means the physical layer under all software: electricity, signals, small chips that control everyday devices, and the wireless links between them. Embedded systems are small computers built into things like a microwave, a smartwatch or a smart meter, running one program that controls that device. This introduction wires nothing and installs nothing. It puts you on the map before the first lesson.

## Before you start
<!-- bite: 988da60d-9fba-4d16-9d52-6b9babc1d910 -->

Nothing from another subject is required before the first lesson, because it starts with electricity itself. You need only to read carefully and respect limits as the lessons state them. One habit the index puts before wiring anything is worth naming now as orientation: read a part's limits sheet and the maker's example circuit before you connect a real part, because mistakes here are physical and a part can burn out.

After this introduction you will be able to:

- say what hardware and embedded systems are, in your own words;
- name the route in order;
- say how this subject differs from software work;
- know the electrical starting point of the first lesson.

## Think of it like this
<!-- bite: f49d5b27-4873-48dc-9313-3ef7bdf1dbf2 -->

Think of a devices senses, hands and nerves. Sensors are the senses: they feel heat, light and touch. A tiny chip is the part that decides, in its small and focused way. Motors, lights and relays are the hands that act on the decision. Wires and wireless links are the nerves carrying feeling in and instructions out.

**Where the analogy stops working:** a body heals and forgives rough treatment. A circuit does neither quite so kindly. Push too much electricity through a part and it gets hot and dies, which is why this subject treats limits, measurements and careful reading as part of the work, not as paperwork before the work.

## What hardware is
<!-- bite: b97500b1-051c-429b-aa12-5b4114524eba -->

Hardware and embedded systems are about computers that live inside physical things and deal with the real world directly. The computer inside is usually a microcontroller: a tiny, cheap chip holding a processor, a little memory and pins to the outside world. Through those pins it reads sensors such as temperature, light and buttons, and controls actuators such as lights, motors and relays. Many such devices also talk wirelessly, which is what makes the internet of things.

This subject covers that physical layer from the ground up: electricity, signals, microcontrollers, how chips talk to each other, radio, choosing connections, designing a connected device that lasts on a battery, and turning a circuit into a board that can be manufactured. It differs from software in one important way: mistakes are physical, and you debug with measurements rather than error messages.

## What you'll learn in this subject
<!-- bite: 9f6fa10d-ff75-41cd-9c67-89f382df5493 -->

Read in order. Each lesson builds on the one before:

1. **Electricity**: voltage, current and resistance, power, and the supplies devices run from.
2. **Digital and Analog**: how a chip that knows only numbers measures a smooth real-world signal, and makes one.
3. **Embedded Systems** and **Microcontrollers**: what embedded means, working with little memory, and the popular chip families.
4. **Communication Protocols**, **Radio Frequency** and **Connectivity**: how chips talk to each other, how far wireless reaches, and choosing a link.
5. **IoT Architecture** and **Putting It All Together**: organising connected devices, battery life, and the whole picture in one place.
6. **KiCad Basics**: turning a circuit into a board you can have manufactured.

By the end you will be able to explain how a microcontroller reads the real world and controls things, choose a chip and a wireless link for a device, and design a simple board.

## Check your understanding
<!-- bite: ba76be60-1239-4b61-a8b2-bcfb69b6b968 -->

Try each one before you open the answer.

1. <!-- q: mcq id="d4835bf5" -->
   What should you read before wiring any real component, in this subject?
   - [x] The part's limits sheet and the maker's example circuit, so you never exceed safe limits
   - [ ] A marketing page for the part, and nothing else
   - [ ] Nothing, because software habits are enough for circuits

   <details><summary>Answer</summary>

   The limits sheet tells you what a part must never exceed, and the example circuit shows how the maker wires it correctly. Mistakes here can burn a part out.

   </details>

2. <!-- q: gap id="98a6dc71" answers="random" -->
   A pin connected to nothing reads ___ values, so it should always be pulled to a known level.

   <details><summary>Answer</summary>

   Random. A floating input is one of the strange, intermittent faults this subject teaches you to avoid from the start.

   </details>

3. <!-- q: open id="9aa998ae" -->
   In your own words, what makes an embedded system different from the computer on your desk?

   <details><summary>Answer</summary>

   Model answer: an embedded system is a small computer built into one everyday device, running one controlling program through sensors and actuators, often on very little memory and battery. The desk computer is general-purpose; the embedded one exists to control that one thing.

   </details>

## Before moving on
<!-- bite: 7ff863b0-22ca-4947-bc34-f4a2bea997b2 -->

**Done when** you can summarise this subject in your own words: what embedded systems are, the route in order, and why limits matter more here than in software.

**Next:** [[hardware/01-electricity|Electricity]] is the first lesson, starting with voltage, current and resistance.

## Related
<!-- bite: 06255632-10f1-4f77-9b11-5272b7aeabac -->

- [[hardware/index|Hardware & Embedded]] — the subject index, with the full reading order.
- [[hardware/01-electricity|Electricity]] — the first lesson after this introduction.

## About this lesson
<!-- bite: 461d70a0-7c1f-4e07-8772-91ba1d5b9691 -->

**Level:** beginner orientation. **Covers:** what hardware and embedded systems are, the route in order, and the limits habit. It wires nothing, installs nothing, and teaches no first circuit. **Sources:** the [[hardware/index|subject index]] for the definition, route and golden rule, and [[hardware/01-electricity|Electricity]] for the starting point it hands you to.
