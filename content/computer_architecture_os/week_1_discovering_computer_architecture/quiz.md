# Week 1 - Quiz Questions

Questions set by the module, with the correct answers only.

## Basics of Software and Hardware (1.2.2)

### Name the three essential components in the von Neumann architecture

Control unit, arithmetic logic unit (ALU) and memory.

**Note:** Chapter 2 instead lists the CPU, memory and I/O. The two fit together, because the control unit and ALU are both inside the CPU. See [Von Neumann architecture](content.md#von-neumann-architecture).

### What is the primary purpose of the clock in a computer system?

To synchronise operations by generating a regular sequence of electrical pulses.

### What is a bus?

A bus provides a means for components to exchange data in a computer system.

### Briefly explain the function of logic gates and the relevance of truth tables

Logic gates perform basic logical operations on binary inputs, and truth tables show the output for all possible input combinations.

## Machine-code programs (1.3.6)

All numbers are treated as decimal. The instructions are explained in [Instruction reference](content.md#instruction-reference).

### Trace a division program

```text
START   LDI  R1, 100
        LDI  R2, 25
        DIV  R1, R2, R3
END     HALT
```

| Step | Instruction | R1 | R2 | R3 |
| --- | --- | --- | --- | --- |
| 1 | `LDI R1, 100` | **100** | | |
| 2 | `LDI R2, 25` | 100 | **25** | |
| 3 | `DIV R1, R2, R3` | 100 | 25 | **4** |
| 4 | `HALT` | 100 | 25 | 4 |

**Result:** R3 = 100 / 25 = 4.

### Trace a loop using CMP and JMP

```text
START   LDI  R1, 3
LOOP    LDI  R2, 1
        SUB  R2, R1, R1
        LDI  R2, 0
        CMP  R1, R2
        JMP  NE, LOOP
END     HALT
```

| Step | Instruction | R1 | R2 | Outcome |
| --- | --- | --- | --- | --- |
| 1 | `LDI R1, 3` | **3** | | |
| 2 | `LDI R2, 1` | 3 | **1** | First pass |
| 3 | `SUB R2, R1, R1` | **2** | 1 | 3 - 1 |
| 4 | `LDI R2, 0` | 2 | **0** | |
| 5 | `CMP R1, R2` | 2 | 0 | NE |
| 6 | `JMP NE, LOOP` | 2 | 0 | Jumps to LOOP |
| 7 | `LDI R2, 1` | 2 | **1** | Second pass |
| 8 | `SUB R2, R1, R1` | **1** | 1 | 2 - 1 |
| 9 | `LDI R2, 0` | 1 | **0** | |
| 10 | `CMP R1, R2` | 1 | 0 | NE |
| 11 | `JMP NE, LOOP` | 1 | 0 | Jumps to LOOP |
| 12 | `LDI R2, 1` | 1 | **1** | Third pass |
| 13 | `SUB R2, R1, R1` | **0** | 1 | 1 - 1 |
| 14 | `LDI R2, 0` | 0 | **0** | |
| 15 | `CMP R1, R2` | 0 | 0 | EQ |
| 16 | `JMP NE, LOOP` | 0 | 0 | Does not jump |
| 17 | `HALT` | 0 | 0 | |

**Result:** the program counts R1 down from 3 to 0, so the loop runs three times.

### Trace a program that adds and divides

```text
START   LDI  R1, 5
        LDI  R2, 7
        LDI  R3, 9
        ADD  R1, R2, R1
        ADD  R1, R3, R1
        LDI  R4, 3
        DIV  R1, R4, R1
END     HALT
```

| Step | Instruction | R1 | R2 | R3 | R4 |
| --- | --- | --- | --- | --- | --- |
| 1 | `LDI R1, 5` | **5** | | | |
| 2 | `LDI R2, 7` | 5 | **7** | | |
| 3 | `LDI R3, 9` | 5 | 7 | **9** | |
| 4 | `ADD R1, R2, R1` | **12** | 7 | 9 | |
| 5 | `ADD R1, R3, R1` | **21** | 7 | 9 | |
| 6 | `LDI R4, 3` | 21 | 7 | 9 | **3** |
| 7 | `DIV R1, R4, R1` | **7** | 7 | 9 | 3 |
| 8 | `HALT` | 7 | 7 | 9 | 3 |

**Result:** the program finds the average of 5, 7 and 9, which is 7.

### Write a program to compute 9 x (9 + 3)

```text
START   LDI  R1, 9          R1 = 9
        LDI  R2, 3          R2 = 3
        ADD  R1, R2, R2     R2 = 9 + 3 = 12
        MUL  R1, R2, R3     R3 = 9 x 12 = 108
END     HALT
```

**Result:** R3 = 108. Work out the brackets first. R1 is not overwritten, so its 9 can be used twice. Other correct versions are possible.

## Foundations of Modern Computing (1.4.4)

### What distinguishes a "hidden computer" from other types of computing devices?

It performs dedicated functions within a larger system without direct user interaction.

**Note:** this is another name for an embedded system. You may still press buttons on the product, such as a microwave, but you do not use it as a computer. See [Embedded systems](content.md#embedded-systems).

### In the Internet of Things (IoT), what is the role of embedded computing?

To enable everyday objects to collect, process and exchange data.

### What is an example of "a machine with many facets"?

A smartphone that functions as a camera, GPS and communication device.

### How have smartphones influenced processor technology the most?

By driving the demand for low-power, high-performance processors.

## Week 1 Review (1.7)

### What is a key characteristic of von Neumann architecture?

Shared memory for data and instructions.

### Which component fetches and executes instructions in the von Neumann architecture?

The control unit.

**Note:** the control unit directs the fetching and execution of instructions. The ALU does the arithmetic and logic.

### What is a significant limitation of von Neumann architecture?

The von Neumann bottleneck.

### In von Neumann architecture, what occurs sequentially?

Data and instruction processing. They share one bus, so they must take turns.

### What is the primary purpose of a clock signal in a digital system?

To synchronise operations.

### What does the frequency of a clock signal determine?

The speed of instruction execution.

**Note:** this is true for a given processor and program. When comparing different processors, CPI and instruction count matter too. See [What defines performance](content.md#what-defines-performance).

### What unit is typically used to measure clock speed?

Hertz (Hz).

### How many clock cycles does a 3 GHz processor perform?

3 billion clock cycles per second. These are cycles, not instructions.

### Why does Amdahl's Law not accurately predict performance in real-world systems?

It assumes perfect parallelism and zero overhead.

### According to Amdahl's Law, what happens to the overall speedup if the non-parallelisable portion is large?

Speedup decreases, because the maximum is 1 / (1 - P). It never falls below 1 under Amdahl's Law.
