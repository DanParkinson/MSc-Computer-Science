# Week 1 - Discovering Computer Architecture

**Other files:** [Key takeaways](key_takeaways.md) · [Equations](equations.md) · [Example answers](example_answers.md) · [Quiz](quiz.md) · [Practice exam](../practice_exam.md)

## Contents

- **[Von Neumann architecture](#von-neumann-architecture)**: [Stored-program principle](#stored-program-principle) · [Von Neumann bottleneck](#von-neumann-bottleneck) · [Ways to reduce the bottleneck](#ways-to-reduce-the-bottleneck) · [Challenges by workload](#challenges-by-workload) · [Von Neumann vs Harvard](#von-neumann-vs-harvard)
- **[Buses](#buses)**
- **[Clock signal](#clock-signal)**
- **[Fetch-decode-execute cycle](#fetch-decode-execute-cycle)**: [Inside the CPU](#inside-the-cpu) · [Micro-instructions and microsequences](#micro-instructions-and-microsequences)
- **[Machine-code programs](#machine-code-programs)**: [Instruction reference](#instruction-reference) · [How to write a trace](#how-to-write-a-trace) · [Example program and trace](#example-program-and-trace)
- **[What defines performance](#what-defines-performance)**: [Performance metrics](#performance-metrics) · [Memory vs core CPU](#memory-vs-core-cpu) · [Speed vs complexity](#speed-vs-complexity) · [Comparing processors](#comparing-processors)
- **[Power and heat](#power-and-heat)**
- **[Beating the performance barrier](#beating-the-performance-barrier)**: [Pipelining](#pipelining) · [Data hazards](#data-hazards) · [Superscalar](#superscalar) · [Branch prediction](#branch-prediction) · [Speculative execution](#speculative-execution) · [Multicore and GPUs](#multicore-and-gpus) · [Processor trends](#processor-trends)
- **[Amdahl's Law](#amdahls-law)**
- **[Types of computer](#types-of-computer)**: [General-purpose vs application-specific](#general-purpose-vs-application-specific) · [Main types](#main-types) · [Embedded systems](#embedded-systems) · [Safety-critical and real-time systems](#safety-critical-and-real-time-systems) · [ARM vs x86](#arm-vs-x86)
- **[Background](#background)**: [Units](#units) · [Logic gates](#logic-gates) · [Software](#software) · [Technology](#technology)

## Von Neumann architecture

A model of a computer, described in 1945, in which a **processor, main memory and input/output (I/O)** are joined by a system bus. Most general-purpose computers are still based on it.

```text
┌──────────────── CPU ────────────────┐
│  Control Unit    ALU    Registers   │
└──────────────────┬──────────────────┘
                   │
═══════════════ System bus ═══════════════
         │                       │
┌────────┴────────┐     ┌────────┴────────┐
│   Main memory   │     │   Input/output  │
│ instructions +  │     │ keyboard, disk, │
│      data       │     │ sensors, network│
└─────────────────┘     └─────────────────┘
```

| Component | Role |
| --- | --- |
| Control unit | Directs the fetching, decoding and execution of instructions |
| ALU | Performs arithmetic and logic |
| Registers | Tiny, very fast storage inside the CPU |
| Main memory | Holds the running program and its data |
| I/O | Connects the computer to users, storage, sensors and networks |

**If asked for the components:** some sources say CPU, memory and I/O. The module quiz says control unit, ALU and memory. Naming all of them, with the control unit and ALU inside the CPU, covers both.

### Stored-program principle

Instructions and data are both held as binary in the **same memory**. The CPU fetches instructions from memory one after another and executes them.

- **Advantage:** loading a different program changes what the computer does, with no change to the hardware. One machine can do many jobs, so it is cheaper to produce and easy to update.
- **Drawback:** instructions and data compete for the same path to memory.

### Von Neumann bottleneck

Instructions and data share one path to memory, so they cannot be transferred at the same time. Memory is also much slower than the CPU, which stalls while it waits.

| Aspect | Meaning | Effect |
| --- | --- | --- |
| **Bandwidth** | How much data can move per second | Limits work on large amounts of data |
| **Latency** | Delay before requested data arrives | Wastes CPU cycles. At 3 GHz, a 100 ns wait costs 300 cycles |

**The impact depends on the workload.** A program that reuses a small amount of data rarely waits. One that scans large datasets may be limited mainly by memory, so a faster CPU barely helps.

**Limitation vs mitigation:** the limitation is the shared, slower path to memory. Caches and prefetching make the CPU wait for it less often, but **do not remove it**. A cache miss still has to use main memory.

### Ways to reduce the bottleneck

| Approach | How it helps | Trade-off |
| --- | --- | --- |
| Cache hierarchy | Keeps frequently used instructions and data close to the CPU | Uses chip area and power. Little help if data is not reused. Hits and misses take different times, so timing varies |
| Modified Harvard | Separate paths to fast instruction and data memory, so both can be accessed at once | More hardware. Main memory and I/O are usually still shared |
| Prefetching | Loads data before it is needed | Wrong guesses waste bandwidth and cache space |
| Wider or faster memory | Raises bandwidth | Cost and power. Latency may not improve |
| Parallel processing (multicore, GPU) | Does more work at once | Limited by [Amdahl's Law](#amdahls-law). More cores compete for the same memory, which can make the bottleneck worse |
| Direct memory access (DMA) | I/O devices transfer data without the CPU moving each item | Still competes for the bus |

### Challenges by workload

Choose a workload, then explain two **different** challenges, when each one matters, and a fix for each.

| Workload | Challenge 1 | Challenge 2 | Suitable approaches |
| --- | --- | --- | --- |
| **Real-time control** (turbine, car brakes) | **Contention:** instruction fetches, sensor readings and outputs compete for the bus, so readings may arrive late | **Jitter:** cache misses, interrupts and bus traffic vary the timing, so a deadline can be missed even if the average is fast | Modified Harvard with on-chip memory. Locking critical code in cache |
| **AI inference** | **Bandwidth:** very large sets of weights must move from memory to the processor | **Energy:** moving data can use more energy than the calculations | GPU or AI accelerator, high-bandwidth memory, large on-chip memory |
| **High-performance computing** | **Shared memory bandwidth:** many cores can demand more data than memory supplies | **Overheads:** cores wait for each other and exchange data | Cache hierarchy, memory split between processors, parallel processing |

### Von Neumann vs Harvard

| | Von Neumann | Harvard |
| --- | --- | --- |
| Memory | Shared by instructions and data | Separate for each |
| Buses | One shared bus | One for program memory, one for data memory and I/O |
| Advantage | Simple, flexible use of memory | Fetch an instruction and access data at the same time |
| Drawback | Bottleneck | More complex, less flexible |
| Typical use | General-purpose computers | Microcontrollers, signal processors |

Modern CPUs often mix the two: separate level 1 instruction and data caches, with one shared main memory.

## Buses

A bus is a group of wires that work together to carry information between several devices. The **system bus**, also called the main bus or host bus, connects the CPU, memory and I/O. It has three parts:

| Bus | Carries | Direction | Width determines |
| --- | --- | --- | --- |
| Address | Which location to access | From the bus master | Maximum addressable memory |
| Data | The contents being moved | Both ways | Bits moved per transfer |
| Control | Read/write, clock, interrupts | Both ways overall | - |

- **Bus master:** the device controlling the bus. There can be only one at a time, and it is usually the CPU.
- **Direct memory access (DMA):** lets an I/O device take control of the bus and transfer data without the CPU moving each item. It still competes with the CPU for the bus.

**Trade-off:** a shared bus is cheap and easy to extend, but devices compete for it.

## Clock signal

The clock is a regular square wave that alternates between 0 and 1. It synchronises operations across the computer.

```text
  rising  falling
    edge  edge
     ↓   ↓
     ┌───┐   ┌───┐   ┌───┐
     │   │   │   │   │   │
─────┘   └───┘   └───┘   └───
     |<----->|
      1 cycle
```

| Term | Meaning |
| --- | --- |
| Rising edge | Change from 0 to 1 |
| Falling edge | Change from 1 to 0 |
| Clock cycle | One full repeat, e.g. from one rising edge to the next |
| Clock period | Time taken by one cycle, in seconds. Equal to 1 / frequency |
| Frequency | Cycles per second, in hertz (Hz). 1 GHz = $10^9$ cycles per second |

**Why edges matter:** an edge is a precise moment, so circuits use it as the signal to act. Registers typically store a new value on one edge, usually the rising one.

**How the clock synchronises the system:** in the module's simple model, each event is linked to one clock cycle. Events take turns on the shared bus, so they do not overlap or clash.

| Clock cycle | Event on the system bus |
| --- | --- |
| 1 | CPU fetches an instruction from memory |
| 2 | CPU sends data to an I/O device |
| 3 | I/O device sends data to memory |
| 4 | CPU sends data to memory |

In real systems, one memory access can take many cycles.

**What limits clock speed?** The slowest path through the circuit (the **critical path**) must settle within one cycle. Higher frequency also means more [power and heat](#power-and-heat).

## Fetch-decode-execute cycle

1. **Fetch:** copy the PC to the address register, then read the instruction from memory into the instruction register. The PC moves to the next instruction.
2. **Decode:** the control unit turns the instruction into control signals.
3. **Execute:** the CPU carries it out: calculate, load, store or jump. A jump changes the PC.

The cycle then repeats. The module also calls this the **fetch-execute cycle**.

### Inside the CPU

The internal organisation of a processor is its **microarchitecture**.

| Part | Job |
| --- | --- |
| Program counter (PC) | Holds the address of the next instruction |
| Address register, or MAR | Holds the memory address being accessed |
| Data register, or MBR / MDR | Holds data moving to or from memory |
| Instruction register (IR) | Holds the current instruction while it is decoded |
| Register file | The block of general registers that programs use, often 8 or 16 |
| Control unit | Decodes instructions and sends control signals in the right order |
| ALU | Performs arithmetic and logic |

Programs can use the general registers directly. The address, data and instruction registers work behind the scenes.

### Micro-instructions and microsequences

Programs are made of instructions, and each instruction is made of smaller steps called **micro-instructions**. The ordered set of steps is its **microsequence**.

**`ADD R0, R1, R5`** means R5 = R0 + R1. In the module's instruction set, the destination comes last.

| Step | What happens |
| --- | --- |
| IF: instruction fetch | PC → address register, then memory → instruction register |
| ID: instruction decode | Control unit works out what to do |
| RR1: register read | R0 → ALU |
| RR2: register read | R1 → ALU |
| ALU, or IE: execute | ALU adds the values |
| WB: write-back | Result → R5 |

At one step per cycle this takes 6 cycles, so CPI = 6. Running one instruction at a time like this is **scalar execution**. A **multi-port register file** can read two registers and write a third at once, which combines the reads and cuts it to 5 steps.

**Different instructions need different steps.** Steps in bold use memory.

| Instruction | Microsequence | Memory accesses |
| --- | --- | --- |
| `ADD R2, R3, R6` | **IF**, ID, RR (R2 and R3), execute, write R6 | 1 |
| `LDI R7, 1056` | **IF**, ID, **DF1**, **DF2**, write R7 | 3 |
| `STO R4, $9022` | **IF**, ID, **DF1**, **DF2**, read R4, **DS1** | 4 |

DF = data fetch and DS = data store, one byte each. `LDI` fetches its two-byte value, and `STO` fetches the two-byte address it will write to. Neither can start until decoding has finished.

## Machine-code programs

The module's example CPU. The aim is to read, trace and write short programs.

### Instruction reference

These are the instructions in the module's example CPU. The destination comes last.

| Instruction | What it does |
| --- | --- |
| `ADD Rx, Ry, Rz` | Rz = Rx + Ry |
| `SUB Rx, Ry, Rz` | Rz = Ry - Rx ("subtract x from y") |
| `MUL Rx, Ry, Rz` | Rz = Rx × Ry |
| `DIV Rx, Ry, Rz` | Rz = Rx / Ry, dropping any remainder |
| `LDI Rx, nn` | Puts the number nn in Rx |
| `LOAD [Rx], Ry` | Copies from the memory address in Rx to Ry |
| `STO Rx, $nnnn` | Copies Rx to memory address nnnn |
| `INC Rx` | Adds 1 to Rx |
| `CMP Rx, Ry` | Compares two registers: equal (EQ) or not equal (NE) |
| `JMP NE, LABEL` | Jumps to the label if the last comparison was NE. Otherwise carries on to the next instruction |
| `HALT` | Stops the program |

**Watch the order for `SUB` and `DIV`.** They work in opposite directions. The pipelining lecture also uses `SUB R6, 5, R6` to mean R6 - 5, which does not follow the rule above. Use the definition in the question, or state your assumption.

### How to write a trace

1. Use one row for each instruction **executed**, not each line of the program. A loop repeats its rows.
2. Give every register a column, and update only the destination.
3. Read the source registers before changing the destination, as they may be the same register.
4. For `CMP`, write EQ or NE. For `JMP`, write whether it jumps.
5. Finish with `HALT` and state the result.

For a loop, check how the counter changes, when the condition fails and how many times the loop runs. See the [traced loop](quiz.md#trace-a-loop-using-cmp-and-jmp).

### Example program and trace

A **program trace** shows how registers change as each instruction runs. This program finds the average of three numbers in memory. Addresses are in hexadecimal, and memory holds 1000 = 6, 1001 = 8, 1002 = 3.

| PC | Instruction | Meaning | Result |
| --- | --- | --- | --- |
| 0000 | `LDI R7, 1000` | Put the number 1000 in R7 | R7 = 1000 |
| 0003 | `LOAD [R7], R0` | Copy from the address in R7 | R0 = 6 |
| 0004 | `LDI R7, 1001` | | R7 = 1001 |
| 0007 | `LOAD [R7], R1` | | R1 = 8 |
| 0008 | `ADD R0, R1, R0` | R0 = R0 + R1 | R0 = 14 |
| 0009 | `LDI R7, 1002` | | R7 = 1002 |
| 000C | `LOAD [R7], R1` | | R1 = 3 |
| 000D | `ADD R0, R1, R0` | | R0 = 17 |
| 000E | `LDI R2, 3` | Put the number 3 in R2 | R2 = 3 |
| 0011 | `DIV R0, R2, R0` | R0 = R0 / R2 | R0 = 5 |

- **`LDI` loads a number written in the instruction. `LOAD [Rx]` loads from the memory address held in Rx.**
- The answer is 5, not 5.67, because integer division drops the remainder.
- The PC rises by 3 after `LDI` because it takes 3 bytes. The others take 1 byte.
- An increment instruction, `INC R7`, could replace the second and third `LDI R7`. The program would still have 10 instructions, but if `INC` took 1 byte it would be 4 bytes shorter and need fewer memory accesses.

## What defines performance

**CPU time = instruction count × CPI ÷ clock rate**

| Factor | Meaning | Affected by |
| --- | --- | --- |
| Instruction count | Instructions the program executes | Algorithm, compiler, ISA |
| CPI | Average clock cycles per instruction | CPU design, memory delays, instruction mix |
| Clock rate | Cycles per second | Circuit design, manufacturing, power |

Improving one factor can worsen another, so compare **execution time on the real workload**.

### Performance metrics

| Metric | Answers |
| --- | --- |
| MIPS (millions of instructions per second) | How much raw work can it do? |
| MIPS per watt | How power efficient is it? |
| Cost per MIPS | How much performance do I get for the price? |
| Purchase plus running cost | What will it cost over its life? |
| Power density | How hard will it be to cool? |
| GOPS / GFLOPS | How many billion operations, or floating-point operations, per second? |

**Limits of MIPS:** CPUs have different instruction sets, so one may need more instructions for the same job. **Peak MIPS** is the maximum under ideal conditions, not what a real program achieves.

**FLOPS** (floating-point operations per second) is a better measure than MIPS for work with lots of floating-point calculations, such as scientific computing.

A **benchmark** is a common test program run on each CPU to compare them on the same work. SciMark, for scientific computing, is one example. Choose one that matches the real workload.

### Memory vs core CPU

Smaller memory is faster but costs more per byte:

```text
Registers → Cache (L1, L2, L3) → Main memory (RAM) → SSD / disk
fastest, smallest                              slowest, largest
```

- **CPU-bound** work, such as heavy calculation, gains from faster or more cores.
- **Memory-bound** work, such as scanning large datasets, gains from more cache and faster memory.
- Raising the clock rate does not shorten memory delays. The CPU just waits for more cycles.

**Performance balance** means designing the whole system so that no part holds the rest back.

### Speed vs complexity

Every gate adds delay, uses power and generates heat. Gates connected **in series** add their delays together, so the circuit gets slower. The clock must then slow down to match.

| Circuit | Gates | Delay | Maximum clock |
| --- | --- | --- | --- |
| Simple | 1 | 5 ns | 200 MHz |
| Complex, in series | 3 | 13 ns | 77 MHz |
| Complex, in parallel | 4 | 13 ns | 77 MHz |

The third circuit has more gates than the second but is no slower, because it is two separate circuits working side by side. **Complexity usually adds delay, but parallelism can avoid it.**

- **RISC vs CISC:** many complex CISC instructions were rarely used effectively. RISC uses a smaller, efficient set, allowing simpler circuits and higher clock speeds.
- **Multicore:** instead of one processor ten times as complex, put ten simpler ones on the same chip. This helps only if the work can be split up.

| | RISC | CISC |
| --- | --- | --- |
| Stands for | Reduced Instruction Set Computer | Complex Instruction Set Computer |
| Work per instruction | Less | More |
| Instruction count | Usually higher | Usually lower |
| CPI | Usually lower | Usually higher |
| Hardware | Simpler | More complex |
| Example | ARM | x86 |

Neither always wins. A complex circuit is worthwhile only if the extra work it does outweighs the slower clock.

### Comparing processors

Match the specification to the workload, and use benchmarks that resemble it.

| Specification | Matters most for | Watch out for |
| --- | --- | --- |
| Clock rate | Single-threaded work | Only comparable between similar designs |
| Cores / threads | Servers, rendering | Little help if the software is single-threaded |
| Cache size | Work that reuses data | Larger caches can be slower to access |
| Memory bandwidth | Large datasets, AI | Often shared by all cores |
| TDP (watts) | Phones, laptops | Not the same as peak power use |
| ISA | Software compatibility | Programs may need recompiling |

## Power and heat

All digital circuits use power, and that power becomes heat.

| | Dynamic power | Static power |
| --- | --- | --- |
| Used when | Transistors switch | The chip is powered, even if idle |
| Depends on clock rate? | Yes: ten times the clock rate means about ten times the power | No: it is a fixed baseline |

**Total power = static power + dynamic power.** Halving the clock rate therefore does not halve total power.

Dynamic power is proportional to $f \times C \times V^2$ (clock frequency × capacitance × voltage squared), so lowering the voltage saves a lot of power.

**Why smaller transistors did not solve the problem:** each one uses less power, but designers fit more of them on a chip and run them faster. **Power density**, the power used in a given space, goes up, and so does the heat to remove.

**What this limits:**

- **Phones and laptops:** a small case can only lose heat so quickly. This can limit performance more than the CPU or battery does.
- **Server farms:** cooling uses power too, so running costs are higher than the CPUs alone suggest.

**Ways to manage it:**

| Method | How it helps | Drawback |
| --- | --- | --- |
| Heatsink, fan, liquid cooling | Removes heat | Adds size, cost and sometimes noise |
| Frequency scaling (throttling) | Lowers the clock when there is less work | Slower, and static power remains |
| Sleep mode | Turns off or slows most of the CPU when idle | Entering and leaving it takes time and energy |
| Multicore | More work at a lower clock rate | Software must be able to run in parallel |

Finishing work quickly and then sleeping can use less power than running slowly all the time. See the [worked example](equations.md#static-and-dynamic-power).

## Beating the performance barrier

Raising the clock rate and adding complexity eventually bring **diminishing returns**: more heat, possibly a higher CPI, and smaller gains. Designers instead found ways to do more at once.

| Approach | Idea | What limits it |
| --- | --- | --- |
| Scalar | One instruction at a time, each finishing before the next starts | Slow |
| Pipelining | Overlap the stages of several instructions | Hazards and branches |
| Superscalar | Start several instructions in each clock cycle | Too few independent instructions |
| Multicore | Several processors on one chip | Software must be split into parallel work |

A superscalar or multicore CPU can therefore beat a simpler CPU that has a higher clock rate.

### Pipelining

Pipelining starts the next instruction before the last one has finished, so different stages of several instructions happen at the same time. It works like an assembly line.

```text
Cycle   1   2   3   4   5   6   7
I1      IF  ID  RR  ALU WB
I2          IF  ID  RR  ALU WB
I3              IF  ID  RR  ALU WB
```

Each instruction still takes 5 cycles, but once the pipeline is full, one finishes every cycle. CPI approaches 1.

| Term | Meaning | Effect of pipelining |
| --- | --- | --- |
| Throughput | Instructions finished per unit of time | Rises a lot |
| Latency | Time for one instruction from start to finish | Rises slightly |

**Pipeline registers** sit between the stages and hold each stage's result. On each rising clock edge, every instruction moves on one stage. The registers add a small delay, which is why latency rises.

- **Clock too slow:** still works, but wastes time.
- **Clock too fast:** signals do not settle in time, so results are wrong.

**What limits pipelining?**

| Limit | Why |
| --- | --- |
| Uneven stages | The clock must suit the slowest stage, so faster stages sit idle |
| Register delay | More stages mean more pipeline registers, so gains shrink |
| Data hazard | An instruction needs a result that is not ready yet |
| Memory conflict | An instruction fetch and a data access cannot share one bus at the same time: the von Neumann bottleneck |
| Branches | The next instruction is not known yet |

See the [pipeline calculations](equations.md#pipelining).

### Data hazards

A **dependency** exists when one instruction uses another's result. In a pipeline it can become a **data hazard** (or register hazard), where a register is read before the new value has been written.

```text
ADD R2, R3, R6     R6 = R2 + R3
SUB R6, 5, R6      R6 = R6 - 5 in the lecture, so it needs the ADD's result
```

```text
Cycle   1   2   3   4   5   6
ADD     IF  ID  RR  IE  RW              writes R6 in cycle 5
SUB         IF  ID  RR  IE  RW          reads R6 in cycle 4: too early
```

**What goes wrong:** suppose R2 = 4, R3 = 6 and R6 starts at 20. The correct answer is (4 + 6) - 5 = 5. The pipeline reads the old R6, so it calculates 20 - 5 = 15.

The ADD's result is then overwritten without ever being used. This is called a **dead store**.

**Fix 1: insert bubbles**

```text
Cycle   1   2   3   4   5   6   7   8
ADD     IF  ID  RR  IE  RW
SUB         IF  ID  --  --  RR  IE  RW
```

The SUB waits two cycles, so it reads R6 after it has been written. The module calls these empty cycles **delay slots** or **pipeline bubbles**.

**Fix 2: fill the gap with useful work**

```text
Cycle              1   2   3   4   5   6   7   8
ADD R2, R3, R6     IF  ID  RR  IE  RW
MUL R1, R2, R4         IF  ID  RR  IE  RW
MUL R2, R3, R5             IF  ID  RR  IE  RW
SUB R6, 5, R6                  IF  ID  RR  IE  RW
```

The two MULs do not use R6, so they can safely move in between. Four instructions now finish in the same 8 cycles.

| | Dynamic scheduling | Static scheduling |
| --- | --- | --- |
| Done by | CPU hardware, while the program runs | Compiler, before the program runs |
| Method in the lecture | Detects the hazard and inserts delays | Moves independent instructions into the gap |
| Advantage | Works without changing the program | Uses the cycles for real work |
| Drawback | Wasted cycles, more hardware | Needs enough independent instructions |

This is a **read after write (RAW)** hazard. A **write after read (WAR)** hazard is the reverse: a register is overwritten before an earlier instruction has read it.

### Superscalar

Superscalar means starting several instructions at once. Pipelining alone starts one per cycle, so its best CPI is 1.

- **Multiple issue:** more than one instruction starts per clock cycle, so CPI can fall below 1.
- **Issue width:** the maximum number started per cycle. A 4-way CPU can start four.
- **Out-of-order completion:** instructions start in order but may finish in a different order.

**Extra hardware needed:** several integer ALUs, a floating-point unit, a branch prediction unit and a register file with more ports. A 3-way design needs six read ports and three write ports.

**Peak vs actual:** a CPU that can start four instructions per cycle might average three, giving a CPI of 1/3 ≈ 0.33. The peak needs exactly the right mix of independent instructions. Four times the potential rarely gives four times the benefit, and the extra complexity may lower the clock rate.

Going from a width of 2 to 4 gave good gains, but 4 to 8 gave much less.

### Branch prediction

At a conditional branch, the CPU does not yet know which instruction comes next. Waiting to find out wastes cycles, called the **branch penalty**. Branch prediction guesses, so fetching can continue.

| | Static prediction | Dynamic prediction |
| --- | --- | --- |
| How it guesses | Fixed rule built into the hardware | Recent behaviour, kept in a **branch history table** |
| Advantage | Simple | Adapts to the program, so usually more accurate |
| Drawback | Only as good as its assumptions | Needs more hardware |

- **Correct guess:** the pipeline keeps going, typically saving one or two cycles.
- **Wrong guess:** the fetched instructions are discarded. This is the **misprediction penalty**.
- **Hit rate:** the proportion of correct guesses. It decides whether prediction is worthwhile.

This matters because as many as 1 in 6 instructions can be branches.

### Speculative execution

This goes further than branch prediction. The CPU **executes** instructions beyond the predicted branch, rather than only fetching them. If the guess was wrong, their effects must be undone.

The gains are larger than with prediction alone, but so are the penalties.

### Multicore and GPUs

- **One more complex core:** doubling complexity gives only about 1.4 times the performance (roughly its square root).
- **Two simpler cores:** can almost double performance, but only if the software can use both.
- **GPU:** many simple units that apply the same operation to lots of data. Using one for non-graphics work is called **GPGPU**.

### Processor trends

- **Transistor counts** kept growing exponentially (Moore's law: doubling roughly every two years).
- **Clock rates levelled off** at around 3 GHz from the early 2000s, and power at around 100 W.
- **Cores per chip** then began to rise.

**Why clocks stopped rising:** power density and heat, RC delay (thinner, closer wires carry signals more slowly) and memory latency.

**Where design is heading:** more cores, a mix of fast and power-saving cores, and specialised units such as GPUs and AI accelerators.

## Amdahl's Law

**Parallel processing** splits a task between several processors. The gain is measured as **speedup**: old time / new time.

**Amdahl's Law:** the speedup of a system is limited by the part that cannot be improved. It is often used for parallel processing, but applies to any optimisation.

| | Maximum speedup | True speedup |
| --- | --- | --- |
| Formula | $\frac{1}{1 - P}$ | $\frac{1}{(1 - P) + \frac{P}{n}}$ |
| Tells you | The upper limit, however good the optimisation | The speedup for a given improvement |

$P$ = proportion of the work that can be optimised, from 0 to 1. $n$ = how many times faster that part becomes, e.g. the number of processors.

**Sense checks:**

| $P$ | Maximum speedup | Meaning |
| --- | --- | --- |
| 0 | 1 | Nothing was optimised, so nothing improves |
| 0.5 | 2 | Optimising half can never do better than twice as fast |
| 0.8 | 5 | The remaining 20% sets the limit |
| 1 | Infinite | Not possible in practice |

**The lecture's example:** 80% of the work can run in parallel and 20% cannot.

```text
1 processor     [ 20% ][            80%            ]   speedup 1
2 processors    [ 20% ][    40%    ]                   speedup 1.67
4 processors    [ 20% ][ 20% ]                         speedup 2.5
1000 processors [ 20% ]                                speedup 4.98
```

The 20% never shrinks, so speedup can never reach 5. See the [worked example](equations.md#amdahls-law).

**Why real systems do worse:** Amdahl's Law assumes perfect parallelism and zero overhead. It leaves out the cost of splitting up work, communicating, waiting for other processors and sharing memory.

**What this means for processor design:**

- Adding cores gives diminishing returns.
- Fast single-core performance still matters, because it speeds up the serial part.
- Mixing a few fast cores with many smaller ones suits both parts of a program.

**The other side:** larger problems often have a larger parallel part. This is why supercomputers can still make good use of thousands of processors.

## Types of computer

No single design suits every use. The right choice depends on the task, cost, power and size.

### General-purpose vs application-specific

| | General-purpose | Application-specific |
| --- | --- | --- |
| Designed for | A wide range of tasks | One task, or a few |
| Strength | Flexible, relatively cheap, mass-produced | Very efficient at its task |
| Weakness | Rarely the best at any one task | Less flexible. High-end designs can be expensive |
| Examples | Desktop, laptop, smartphone, tablet | Weather supercomputer, AI accelerator, DSP |

**Features of a general-purpose computer:** plenty of memory and storage, off-the-shelf parts, a choice of operating systems and software, many connections for peripherals, and a fairly low price.

### Main types

| Type | Main features | Typical processor |
| --- | --- | --- |
| Desktop / laptop | General-purpose, good all-round performance | Intel Core, AMD Ryzen |
| Mobile | General-purpose, compact, power efficient | ARM-based **system on a chip (SoC)** |
| Embedded ("hidden computer") | Dedicated function inside a product | Microcontroller, real-time ARM Cortex-R |
| Server / mainframe | Serves many users at once | Intel Xeon: many cores, large memory |
| Supercomputer | Finishes one huge task as fast as possible | Thousands of CPUs and GPUs |
| Internet of Things (IoT) | Everyday objects that collect, process and exchange data | Low-power embedded chip |
| Wearable / implantable | Tiny, very low power, close to or inside the body | Ultra-low-power chip |

- **SoC:** puts the CPU and many other functions on one chip, saving space and power.
- **A smartphone is general-purpose**, because it runs many kinds of software.
- **DSP:** a processor for repeated maths on signals, such as audio. **AI accelerator:** a processor for neural networks, such as Google's TPU.

### Embedded systems

A combination of hardware and software designed for a dedicated function, often inside a larger product such as a car or medical pump.

- **Priorities:** usually cost, power, size and reliability rather than maximum speed.
- **Differences from a desktop:** fixed software, links to sensors and motors, and often strict timing.
- **Special hardware:** an **ASIC** is a chip made for one job. An **FPGA** is a chip whose circuits can be configured after manufacture.

### Safety-critical and real-time systems

- **Real-time:** must respond within a strict time limit. This means **predictable**, not just fast.
- **Safety-critical:** failure is not acceptable, as in aircraft controls or insulin pumps. Needs fault tolerance, fast recovery and security.

### ARM vs x86

| | ARM | x86 |
| --- | --- | --- |
| Design style | RISC | CISC |
| Strongest in | Embedded and mobile, now also some laptops and servers | Desktops, laptops, servers |
| Priority | Low power, small size | High performance, backward compatibility |
| Who makes chips | Many companies, because ARM **licenses** its designs | Mainly Intel and AMD |

**Why ARM dominates embedded and mobile devices:** low power means longer battery life and less heat, small cores are cheap and leave room for other functions in an SoC, and licensing lets many companies build ARM into their own chips.

**Backward compatible:** new processors still run programs written for older ones. x86 does this by adding instructions and not removing them.

## Background

Less likely to be examined directly, but useful to look up.

### Units

**Which kind of prefix?**

| Used for | Prefix type | Kilo, mega, giga mean |
| --- | --- | --- |
| Memory capacity, addressing and mapping | Binary | $2^{10}$, $2^{20}$, $2^{30}$ |
| Data rates | Decimal | $10^3$, $10^6$, $10^9$ |
| Disk storage | Decimal | $10^3$, $10^6$, $10^9$ |
| Frequency (Hz) and FLOPS | Decimal | $10^3$, $10^6$, $10^9$ |

- **Follow the question first.** If it does not say, the module's default for data sizes is binary.
- **Watch the names:** the official names for binary units are KiB, MiB and GiB. The module often writes KB, MB and GB but still means binary.
- **B is bytes, b is bits.** 1 byte = 8 bits, so 1 MB = 8 Mb.
- **Data capacity** is how much can be stored. **Data rate** is how much can be moved per second.
- **Power** is measured in watts: 1 mW = $10^{-3}$ W, 1 µW = $10^{-6}$ W, 1 nW = $10^{-9}$ W.

Full tables are in the [units reference](equations.md#units-reference).

### Logic gates

A **transistor** acts as a switch: on is 1, off is 0. Transistors form logic gates, gates form circuits, and circuits form a CPU. A **truth table** shows the output for every possible input combination.

| A | B | AND | OR | XOR | NAND | NOR |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| 0 | 1 | 0 | 1 | 1 | 1 | 0 |
| 1 | 0 | 0 | 1 | 1 | 1 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 |

NOT reverses its input. **Combinational** circuits, such as adders, depend only on current inputs. **Sequential** circuits, such as registers, also store a value.

### Software

- **Compiler:** translates the whole program to machine code before it runs. Fast to run, but must be recompiled for each type of CPU.
- **Interpreter:** translates and runs each statement in turn. Portable, but usually slower.
- **Assembly language:** a text form of machine code, converted by an **assembler**.
- **Instruction set architecture (ISA):** the set of instructions a CPU understands, e.g. x86-64 or ARM.
- **Firmware:** software embedded in a device. **BIOS** is low-level software on the motherboard.

### Technology

**Vacuum tubes → transistors → integrated circuits.** Each step was smaller, faster, cheaper and more reliable. Integrated circuits put many transistors on one chip, which shortened signal paths and replaced unreliable soldered joints.
