# Assembly

**Assembly is a way of writing a processor's instructions as short words, like add or mov, instead of numbers; an assembler turns them into machine code.**

The subject starts on the AVR chip in the Arduino Uno, then covers the assembler's own tools, the 8085 and 8086, ARM on the Pico 2 and Raspberry Pi, RISC-V on the Pico 2, and x86-64 on your laptop.

## What you'll build

Parts of **NEPA Watch** in assembly: the status lights, the buzzer and the serial link on the Uno, then the same small programs on the other machines.

## Lessons

### Getting set up

- [[assembly/00-introduction-to-assembly|00 — Introduction to Assembly]]: what assembly is, why learn it, and the five machines this subject covers. *Coming soon.*
- [[assembly/01-setting-up-the-assembly-tools|01 — Setting Up the Assembly Tools]]: avr-as, avr-gcc and avrdude, the Arduino Uno, the simavr and Wokwi simulators, and a check that an assembled blink runs. *Coming soon.*

### Part 1: AVR basics

- [[assembly/02-your-first-avr-program|02 — Your First AVR Program]]: a blinking LED written in assembly, assembled and flashed to the Uno. *Coming soon.*
- [[assembly/03-registers-ldi-and-mov|03 — Registers, LDI and MOV]]: the 32 registers and moving numbers between them. *Coming soon.*
- [[assembly/04-arithmetic-and-the-status-register|04 — Arithmetic and the Status Register]]: adding, subtracting, carries, and the flags each instruction sets. *Coming soon.*
- [[assembly/05-branches-and-loops|05 — Branches and Loops]]: comparing, branching and writing loops. *Coming soon.*
- [[assembly/06-delay-loops-and-cycle-counting|06 — Delay Loops and Cycle Counting]]: counting clock cycles to make an exact delay. *Coming soon.*
- [[assembly/07-memory-sram-and-pointers|07 — Memory: SRAM and Pointers]]: loading and storing with the X, Y and Z pointers, and arrays. *Coming soon.*
- [[assembly/08-program-memory-and-tables|08 — Program Memory and Tables]]: LPM, and reading lookup tables and strings stored in flash. *Coming soon.*
- [[assembly/09-the-stack-call-and-ret|09 — The Stack, CALL and RET]]: subroutines, the stack, and saving registers. *Coming soon.*
- [[assembly/10-calling-conventions|10 — Calling Conventions]]: the rules avr-gcc follows for passing arguments and returning results. *Coming soon.*

### Part 2: AVR and the hardware

- [[assembly/11-i-o-registers|11 — I/O Registers]]: IN, OUT, SBI and CBI, and driving pins directly. *Coming soon.*
- [[assembly/12-timers-in-assembly|12 — Timers in Assembly]]: setting up a timer by its registers. *Coming soon.*
- [[assembly/13-interrupts-and-the-vector-table|13 — Interrupts and the Vector Table]]: the interrupt vector table, writing an interrupt routine, and RETI. *Coming soon.*
- [[assembly/14-uart-in-assembly|14 — UART in Assembly]]: sending and receiving bytes over serial. *Coming soon.*
- [[assembly/15-the-adc-in-assembly|15 — The ADC in Assembly]]: starting a conversion and reading the result. *Coming soon.*
- [[assembly/16-mixing-assembly-and-c|16 — Mixing Assembly and C]]: calling assembly from C and C from assembly, and inline assembly. *Coming soon.*

### Part 3: the assembler's tools

- [[assembly/17-directives-and-how-an-assembler-works|17 — Directives and How an Assembler Works]]: directives, labels, symbols, and the assembler's two passes. *Coming soon.*
- [[assembly/18-macro-assemblers|18 — Macro-Assemblers]]: writing and using macros, parameters, and how a macro is expanded. *Coming soon.*
- [[assembly/19-conditional-assembly|19 — Conditional Assembly]]: assembling different code for different boards with IF, ELSE and ENDIF. *Coming soon.*
- [[assembly/20-object-files-linkers-and-loaders|20 — Object Files, Linkers and Loaders]]: object files, relocation, symbol resolution, and how a linker and loader build a load module. *Coming soon.*
- [[assembly/21-linker-scripts-and-the-memory-map|21 — Linker Scripts and the Memory Map]]: telling the linker where code and data go on the chip. *Coming soon.*

### Part 4: the 8085 and 8086

- [[assembly/22-the-8085-programming-model|22 — The 8085 Programming Model]]: the 8085's registers, flags, pins and memory. *Coming soon.*
- [[assembly/23-8085-instructions-and-addressing-modes|23 — 8085 Instructions and Addressing Modes]]: the instruction groups and the five addressing modes. *Coming soon.*
- [[assembly/24-8085-programs|24 — 8085 Programs]]: arithmetic, loops, arrays, and tracing a program by hand. *Coming soon.*
- [[assembly/25-8085-interrupts-and-i-o|25 — 8085 Interrupts and I/O]]: the 8085's interrupts, IN and OUT, and the 8255 from software. *Coming soon.*
- [[assembly/26-the-8086-programming-model|26 — The 8086 Programming Model]]: the 8086's registers, segments and the 20-bit address. *Coming soon.*
- [[assembly/27-8086-instructions-and-addressing-modes|27 — 8086 Instructions and Addressing Modes]]: the instruction groups and every addressing mode. *Coming soon.*
- [[assembly/28-8086-programs|28 — 8086 Programs]]: arithmetic, strings, procedures, and tracing a program by hand. *Coming soon.*
- [[assembly/29-8086-interrupts|29 — 8086 Interrupts]]: the interrupt vector table, INT, and hardware interrupts. *Coming soon.*
- [[assembly/30-the-motorola-6800-and-68000|30 — The Motorola 6800 and 68000]]: a short look at Motorola's design and how it differs from Intel's. *Coming soon.*

### Part 5: ARM

- [[assembly/31-arm-thumb-on-the-pico-2|31 — ARM Thumb on the Pico 2]]: the Cortex-M33's registers and a first program on the Pico 2. *Coming soon.*
- [[assembly/32-thumb-memory-branches-and-the-stack|32 — Thumb: Memory, Branches and the Stack]]: loads and stores, branches, and functions on the Cortex-M. *Coming soon.*
- [[assembly/33-cortex-m-interrupts|33 — Cortex-M Interrupts]]: the NVIC, the vector table, and an interrupt routine in assembly. *Coming soon.*
- [[assembly/34-aarch64-on-the-raspberry-pi|34 — AArch64 on the Raspberry Pi]]: 64-bit ARM on the Pi 4 and 5: registers and a first program using Linux system calls. *Coming soon.*
- [[assembly/35-aarch64-functions|35 — AArch64 Functions]]: the calling convention, the stack, and calling C. *Coming soon.*

### Part 6: RISC-V

- [[assembly/36-risc-v-on-the-pico-2|36 — RISC-V on the Pico 2]]: the Pico 2's RISC-V cores, the registers, and a first program. *Coming soon.*
- [[assembly/37-risc-v-loads-stores-and-branches|37 — RISC-V Loads, Stores and Branches]]: the load/store design and RISC-V's branches. *Coming soon.*
- [[assembly/38-risc-v-functions-and-the-abi|38 — RISC-V Functions and the ABI]]: calls, the stack, and the register naming rules. *Coming soon.*
- [[assembly/39-risc-v-interrupts|39 — RISC-V Interrupts]]: traps, the CSRs, and an interrupt routine. *Coming soon.*

### Part 7: x86-64

- [[assembly/40-x86-64-on-your-laptop|40 — x86-64 on Your Laptop]]: a first program on your own computer using Linux system calls. *Coming soon.*
- [[assembly/41-x86-64-registers-flags-and-addressing|41 — x86-64 Registers, Flags and Addressing]]: the registers, the flags and the addressing modes. *Coming soon.*
- [[assembly/42-x86-64-functions-and-the-system-v-abi|42 — x86-64 Functions and the System V ABI]]: calls, the stack frame, and the calling convention. *Coming soon.*
- [[assembly/43-calling-c-from-x86-64|43 — Calling C from x86-64]]: calling the C library, and being called from C. *Coming soon.*
- [[assembly/44-reading-compiler-output|44 — Reading Compiler Output]]: reading what the compiler made of your code, on Godbolt and with objdump. *Coming soon.*

### Part 8: putting it together

- [[assembly/45-five-machines-side-by-side|45 — Five Machines Side by Side]]: the same small program in AVR, 8086, ARM, RISC-V and x86-64, and what the differences teach. *Coming soon.*

## Related

- [[machine-code/index|Machine Code]]: the numbers these words become
- [[embedded/index|Embedded Systems]] · [[computer-architecture/index|Computer Architecture]] · [[compilers/index|Compilers]]

*Source: [scaffold] — drafted from CPE 401 (CCMAS) and SSG 434 (old UNILAG) plus the AVR, ARM, RISC-V and x86-64 manuals. Planned 2026-12-17; every lesson is still a stub.*
