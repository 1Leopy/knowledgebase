# Machine Code

**Machine code is the numbers a processor actually runs: each instruction is a pattern of bits that the chip decodes and carries out.**

This subject works on the AVR chip in the Arduino Uno first, encoding and decoding instructions by hand, then builds an emulator in Python that runs a real Uno program. The last part compares the 8085/8086, ARM, RISC-V and x86-64.

## What you'll build

An **AVR emulator in Python** that loads a real Uno .hex file, runs it instruction by instruction, and blinks an LED in the terminal.

## Lessons

### Getting set up

- [[machine-code/00-introduction-to-machine-code|00 — Introduction to Machine Code]]: what machine code is, why read the raw bits, and the AVR emulator you will build. *Coming soon.*
- [[machine-code/01-setting-up-the-machine-code-tools|01 — Setting Up the Machine Code Tools]]: avr-gcc, avr-objdump, the simavr simulator and Python, with a check that you can dump the bytes of a program. *Coming soon.*

### Part 1: the bits

- [[machine-code/02-bits-bytes-words-and-hex|02 — Bits, Bytes, Words and Hex]]: counting in binary and hexadecimal, and reading bytes the way the chip stores them. *Coming soon.*
- [[machine-code/03-what-an-instruction-is|03 — What an Instruction Is]]: the opcode and its operands, and how one number tells the processor what to do. *Coming soon.*
- [[machine-code/04-the-atmega328p-s-memory|04 — The ATmega328P's Memory]]: flash, SRAM, the 32 registers and the I/O space, and where each lives. *Coming soon.*
- [[machine-code/05-reading-the-instruction-set-manual|05 — Reading the Instruction Set Manual]]: how the AVR manual describes each instruction, its bit pattern and the flags it changes. *Coming soon.*

### Part 2: encoding by hand

- [[machine-code/06-register-instructions|06 — Register Instructions]]: encoding ADD, SUB and MOV by hand, bit by bit. *Coming soon.*
- [[machine-code/07-immediate-instructions|07 — Immediate Instructions]]: LDI, SUBI and ANDI: putting a number inside the instruction, and why only registers 16 to 31. *Coming soon.*
- [[machine-code/08-branches-1-relative-jumps|08 — Branches 1: Relative Jumps]]: RJMP and working out the jump offset in two's complement. *Coming soon.*
- [[machine-code/09-branches-2-flags-and-conditions|09 — Branches 2: Flags and Conditions]]: the status register and conditional branches like BREQ and BRNE. *Coming soon.*
- [[machine-code/10-loading-and-storing|10 — Loading and Storing]]: LD and ST with the X, Y and Z pointer registers. *Coming soon.*
- [[machine-code/11-calls-and-the-stack|11 — Calls and the Stack]]: RCALL, RET, PUSH and POP, and the bytes they leave on the stack. *Coming soon.*
- [[machine-code/12-two-word-instructions|12 — Two-Word Instructions]]: JMP, CALL, LDS and STS, which need 32 bits. *Coming soon.*

### Part 3: files and fetching

- [[machine-code/13-the-intel-hex-format|13 — The Intel HEX Format]]: reading a .hex file line by line: byte count, address, record type and checksum. *Coming soon.*
- [[machine-code/14-from-c-to-hex|14 — From C to Hex]]: following one line of C through compiling, assembling and linking to the bytes in flash. *Coming soon.*
- [[machine-code/15-disassembling-by-hand|15 — Disassembling by Hand]]: turning bytes back into instructions with the manual. *Coming soon.*

### Part 4: building an emulator

- [[machine-code/16-emulator-1-loading-the-program|16 — Emulator 1: Loading the Program]]: a Python program that reads a .hex file into an emulated flash. *Coming soon.*
- [[machine-code/17-emulator-2-fetch-decode-execute|17 — Emulator 2: Fetch, Decode, Execute]]: the main loop of a processor, and the first instructions working. *Coming soon.*
- [[machine-code/18-emulator-3-flags-and-branches|18 — Emulator 3: Flags and Branches]]: the status register and the branch instructions. *Coming soon.*
- [[machine-code/19-emulator-4-the-stack-and-calls|19 — Emulator 4: The Stack and Calls]]: SRAM, the stack pointer, calls and returns. *Coming soon.*
- [[machine-code/20-emulator-5-i-o-registers|20 — Emulator 5: I/O Registers]]: a pin register that blinks an LED in the terminal. *Coming soon.*
- [[machine-code/21-emulator-6-a-real-uno-program|21 — Emulator 6: A Real Uno Program]]: running a program built for the Uno and checking it against simavr. *Coming soon.*

### Part 5: other machines

- [[machine-code/22-8085-and-8086-opcodes|22 — 8085 and 8086 Opcodes]]: hand-assembling 8085 and 8086 programs to hex, the way exam questions ask. *Coming soon.*
- [[machine-code/23-arm-encoding|23 — ARM Encoding]]: Thumb's 16-bit instructions on the Pico 2 and AArch64's 32-bit ones on the Raspberry Pi. *Coming soon.*
- [[machine-code/24-risc-v-encoding|24 — RISC-V Encoding]]: RISC-V's six instruction formats and why they make decoding simple. *Coming soon.*
- [[machine-code/25-x86-64-encoding|25 — x86-64 Encoding]]: variable-length instructions, prefixes and the ModRM byte. *Coming soon.*

## Related

- [[assembly/index|Assembly]]: the same instructions written as words instead of numbers
- [[computer-architecture/index|Computer Architecture]] · [[how-computers-work/index|How Computers Work]]
- [[embedded/index|Embedded Systems]]

*Source: [scaffold] — drafted around the ATmega328P (AVR) instruction set, with exam-style 8085/8086 hand assembly. Planned 2026-12-17; every lesson is still a stub.*
