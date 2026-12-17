# Embedded Rust (Pico 2)

**Embedded Rust is Rust used on a microcontroller without the standard library, where the compiler checks that two parts of the code never fight over the same pin.**

You need some [[languages/03-rust/index|Rust]] first: ownership, traits and Result.

## What you'll build

**NEPA Watch**, a home power monitor: it notices whether the house is on grid power, generator or inverter, measures voltage and energy used, estimates how fast prepaid units or fuel are going, and warns about low or high voltage before it damages appliances. This subject builds the measuring node, and a Raspberry Pi hub keeps the history and shows a dashboard on your phone. Mains voltage is measured only through an isolated sensor module (PZEM-004T), and every lesson runs on a simulator first.

## Lessons

### Getting set up

- [[embedded/tools/embedded-rust/00-introduction-to-embedded-rust|00 — Introduction to Embedded Rust]]: what Embedded Rust is, what you will build with it, and what to ready before lesson 01. *Coming soon.*
- [[embedded/tools/embedded-rust/01-installing-and-setting-up-embedded-rust|01 — Installing and Setting Up Embedded Rust]]: rustup with the Arm target, probe-rs, the rp-hal and Embassy crates, the Raspberry Pi Pico 2, and a check that the LED blinks. *Coming soon.*

### Part 1: first light

- [[embedded/tools/embedded-rust/02-your-first-embedded-rust-program|02 — Your First Embedded Rust Program]]: a blinking LED, and following the code from the editor to the chip on the Raspberry Pi Pico 2. *Coming soon.*
- [[embedded/tools/embedded-rust/03-digital-output|03 — Digital Output]]: the NEPA Watch status lights: green for grid, amber for generator, red for an outage. *Coming soon.*
- [[embedded/tools/embedded-rust/04-digital-input|04 — Digital Input]]: buttons with pull-ups and debouncing, and a button that silences the alarm. *Coming soon.*
- [[embedded/tools/embedded-rust/05-structuring-the-firmware|05 — Structuring the Firmware]]: splitting the code into drivers and logic so it can be tested, and the main loop. *Coming soon.*

### Part 2: time and events

- [[embedded/tools/embedded-rust/06-timers-1|06 — Timers 1]]: replacing delays with a hardware timer, and a clock tick the whole device shares. *Coming soon.*
- [[embedded/tools/embedded-rust/07-timers-2-pwm|07 — Timers 2: PWM]]: a buzzer that beeps different tones, and a dimmable screen backlight. *Coming soon.*
- [[embedded/tools/embedded-rust/08-interrupts-1|08 — Interrupts 1]]: catching the moment grid power goes or comes back with an external interrupt. *Coming soon.*
- [[embedded/tools/embedded-rust/09-interrupts-2|09 — Interrupts 2]]: timer interrupts, sharing data with the main code safely, and critical sections. *Coming soon.*
- [[embedded/tools/embedded-rust/10-a-state-machine-for-the-power-source|10 — A State Machine for the Power Source]]: grid, generator, inverter and outage as states, and the events that move between them. *Coming soon.*

### Part 3: measuring power

- [[embedded/tools/embedded-rust/11-analog-input|11 — Analog Input]]: the ADC, reading a low DC voltage safely, and turning the reading into volts. *Coming soon.*
- [[embedded/tools/embedded-rust/12-sampling-ac|12 — Sampling AC]]: many samples a second, and working out the RMS voltage from them. *Coming soon.*
- [[embedded/tools/embedded-rust/13-uart-1|13 — UART 1]]: printing to the computer over serial, and a simple command line on the device. *Coming soon.*
- [[embedded/tools/embedded-rust/14-uart-2-the-energy-sensor|14 — UART 2: The Energy Sensor]]: talking to the isolated PZEM-004T module to read voltage, current, power and energy. *Coming soon.*
- [[embedded/tools/embedded-rust/15-grid-generator-or-inverter|15 — Grid, Generator or Inverter]]: telling the three sources apart from voltage, frequency and how they switch. *Coming soon.*

### Part 4: showing and keeping

- [[embedded/tools/embedded-rust/16-i2c-the-real-time-clock|16 — I2C: The Real-Time Clock]]: a clock chip on I2C, and stamping every power change with the date and time. *Coming soon.*
- [[embedded/tools/embedded-rust/17-the-screen|17 — The Screen]]: a small display on I2C or SPI, and a screen layout for source, voltage and units left. *Coming soon.*
- [[embedded/tools/embedded-rust/18-saving-events|18 — Saving Events]]: keeping the event log in EEPROM or flash so it survives a reset. *Coming soon.*
- [[embedded/tools/embedded-rust/19-voltage-warnings|19 — Voltage Warnings]]: low and high voltage thresholds, hysteresis so the alarm does not chatter, and the buzzer. *Coming soon.*
- [[embedded/tools/embedded-rust/20-low-power|20 — Low Power]]: sleep modes so the node runs for days on its backup battery. *Coming soon.*

### Part 5: joining the hub

- [[embedded/tools/embedded-rust/21-a-message-format|21 — A Message Format]]: a small message the node sends the Raspberry Pi hub, with checks so a broken message is caught. *Coming soon.*
- [[embedded/tools/embedded-rust/22-sending-to-the-hub|22 — Sending to the Hub]]: sending readings to the hub over serial, or over Wi-Fi where the board has it. *Coming soon.*
- [[embedded/tools/embedded-rust/23-reliability|23 — Reliability]]: the watchdog timer, brown-out detection, and coming back up cleanly after a power cut. *Coming soon.*

### Part 6: quality and shipping

- [[embedded/tools/embedded-rust/24-testing-1-the-logic|24 — Testing 1: The Logic]]: unit tests for the state machine and the maths, run on the laptop with no board. *Coming soon.*
- [[embedded/tools/embedded-rust/25-testing-2-on-the-simulator-and-the-board|25 — Testing 2: On the Simulator and the Board]]: running the firmware in a simulator, then checking it on the real board. *Coming soon.*
- [[embedded/tools/embedded-rust/26-debugging|26 — Debugging]]: a debugger on the board, a logic analyser on the buses, and finding a real bug with both. *Coming soon.*
- [[embedded/tools/embedded-rust/27-memory-and-size|27 — Memory and Size]]: how much flash and RAM the firmware uses, stack depth, and making it smaller. *Coming soon.*
- [[embedded/tools/embedded-rust/28-updating-the-firmware|28 — Updating the Firmware]]: bootloaders, updating a device in the house without opening it, and rolling back. *Coming soon.*
- [[embedded/tools/embedded-rust/29-from-breadboard-to-a-box|29 — From Breadboard to a Box]]: a soldered board, an enclosure, and the safety checklist before it goes near mains. *Coming soon.*

## Related

- [[embedded/index|Embedded Systems]]: the ideas behind every lesson here
- [[embedded/tools/index|All embedded tools]]

*Source: [scaffold] — follows the shared embedded tool list, so every tool builds NEPA Watch in the same order. Planned 2026-12-17; every lesson is still a stub.*
