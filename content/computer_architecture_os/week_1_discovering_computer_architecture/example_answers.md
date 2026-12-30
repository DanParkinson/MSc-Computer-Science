# Week 1 - Example Answers

The first answer is to a practice exam question. The rest are practice questions made up from the module's topics. For how to pick up marks, see [Practice exam](../practice_exam.md#how-to-pick-up-marks).

## Contents

- [Von Neumann essay (practice exam)](#von-neumann-essay-practice-exam)
- [Explain how a CPU executes an instruction such as ADD R0, R1, R5](#explain-how-a-cpu-executes-an-instruction-such-as-add-r0-r1-r5)
- [Explain how pipelining improves performance and what limits it](#explain-how-pipelining-improves-performance-and-what-limits-it)
- [Explain what a data hazard is and how it can be resolved](#explain-what-a-data-hazard-is-and-how-it-can-be-resolved)
- [Discuss how processor design has changed since clock speeds stopped rising](#discuss-how-processor-design-has-changed-since-clock-speeds-stopped-rising)
- [Explain what a clock signal is and why a computer needs one](#explain-what-a-clock-signal-is-and-why-a-computer-needs-one)
- [Discuss how the trade-off between speed and complexity affects processor design](#discuss-how-the-trade-off-between-speed-and-complexity-affects-processor-design)
- [Discuss how heat and power constraints influence processor design](#discuss-how-heat-and-power-constraints-influence-processor-design)
- [Explain how increasing clock frequency can help and hinder performance, and how modern systems have adapted](#explain-how-increasing-clock-frequency-can-help-and-hinder-performance-and-how-modern-systems-have-adapted)
- [Explain branch prediction and speculative execution](#explain-branch-prediction-and-speculative-execution)
- [Explain why ARM has become dominant in embedded and mobile devices](#explain-why-arm-has-become-dominant-in-embedded-and-mobile-devices)
- [Explain how the needs of embedded systems have influenced processor design](#explain-how-the-needs-of-embedded-systems-have-influenced-processor-design)
- [Using Amdahl's Law, discuss the challenges of relying on parallel processing](#using-amdahls-law-discuss-the-challenges-of-relying-on-parallel-processing)
- [Recommend a processor for a database server](#recommend-a-processor-for-a-database-server)

## Von Neumann essay (practice exam)

*Practice exam, question 1. Suggested length: 450-550 words in total. The workload here is real-time control.*

**(a) Explain the stored-program principle and the roles of the processor, main memory and I/O. Assess one advantage.**

In a von Neumann computer, instructions and data are both held as binary in the same main memory. This is the stored-program principle. The processor fetches each instruction from memory, the control unit decodes it, and the processor executes it, for example by using the ALU. Main memory holds the running program and its data. Input/output connects the system to users, sensors and storage. A system bus joins these parts.

The main advantage is flexibility. Loading a new program changes what the computer does without changing its hardware, so one machine can perform many tasks. This makes general-purpose computers cheaper to produce and easier to update, although a specialised design may be faster at a single task.

**(b) Critically analyse the bottleneck and its implications. Distinguish the limitation from mitigation.**

The von Neumann bottleneck arises because instructions and data share one path to memory. Limited bandwidth restricts how much can be transferred per second, while latency delays each request. For example, a 3 GHz processor waiting 100 ns for memory loses about 300 cycles. A faster clock would not shorten that wait.

The impact depends on the workload. A program that reuses a small amount of data may rarely wait, whereas one that scans large datasets may be limited mainly by memory. The underlying limitation is the shared, slower path. Caching and prefetching reduce how often the processor waits for it, but do not remove it, because a cache miss must still use main memory.

**(c) Critically examine two challenges for one workload.**

A turbine control system must read sensors and adjust valves before strict deadlines. The first challenge is contention. Instruction fetches, sensor readings and control outputs compete for the same bus. If many sensors report together, a reading may be delayed and the controller may act on old data. This matters most when traffic approaches the capacity of the bus.

The second challenge is unpredictable timing. Bus traffic, interrupts and cache misses change how long each control cycle takes. This variation, called jitter, can cause a missed deadline even when average performance is good. It matters most when little spare time is left before each deadline.

**(d) Critically evaluate two approaches, with a trade-off for each.**

A modified Harvard design addresses contention. Separate paths to on-chip instruction and data memory let the processor fetch an instruction while reading sensor data. This suits a control loop, which does both continuously. However, it needs more hardware, and I/O devices may still share a bus, so contention is reduced rather than removed.

A cache hierarchy addresses slow memory. Control code repeats, so keeping it close to the processor reduces average access time and bus traffic. The trade-off is predictability: a miss takes much longer than a hit, which could worsen the jitter described in (c). Critical code can be locked in the cache, but this leaves less space for other tasks.

Overall, the modified Harvard design is the better first choice here. It reduces contention with more predictable timing, which matters more than average speed in a real-time system.

**Key points:** each part answers its command word, effects are explained with reasons, a figure supports the bottleneck, the two challenges are different, and each approach in (d) links back to a challenge in (c).

## Explain how a CPU executes an instruction such as ADD R0, R1, R5

The CPU follows the fetch-decode-execute cycle, and each instruction is carried out as a sequence of smaller micro-instructions.

To fetch the instruction, the CPU copies the program counter to the address register and reads memory into the instruction register. The program counter then moves to the next instruction. The control unit decodes the instruction and generates the control signals needed.

For this instruction, the values in R0 and R1 are read from the register file and sent to the ALU. The ALU adds them, and the result is written back to R5.

At one step per cycle this takes six cycles, giving a CPI of 6. A multi-port register file allows both registers to be read together, and pipelining overlaps this instruction with others. The CPI can then approach 1.

**Key points:** stages in order, role of the PC, address register and instruction register, control unit, ALU, write-back, micro-instructions, CPI.

## Explain how pipelining improves performance and what limits it

Pipelining divides instruction execution into stages separated by registers. While one instruction is being executed, the next is being decoded and another is being fetched. Once the pipeline is full, one instruction can finish in every clock cycle.

This improves throughput, not the time taken by each instruction. For example, a 300 ps computation with a 20 ps register completes 3.125 billion instructions per second. Split into three equal stages, the clock period falls to 120 ps and throughput rises to 8.33 billion, about 2.67 times as many. Latency rises slightly, from 320 to 360 ps, because of the extra registers.

Several factors limit the gain. The clock must suit the slowest stage, so uneven stages waste time. Adding more stages adds more register delay. A data hazard occurs when an instruction needs a result that is not ready, and a branch means the next instruction is not yet known. An instruction fetch and a data access may also compete for the same memory bus.

Instruction scheduling, branch prediction and caches reduce these problems, but do not remove them. Real pipelines therefore achieve less than their ideal speedup.

**Key points:** overlapping stages, throughput vs latency, numerical example, slowest stage, register delay, hazards, solutions, judgement.

## Explain what a data hazard is and how it can be resolved

A data hazard occurs in a pipeline when an instruction needs a register value that an earlier instruction has not yet written. Consider ADD R2, R3, R6 followed by SUB R6, 5, R6. In a five-stage pipeline, the ADD writes R6 in cycle 5, but the SUB reads it in cycle 4. The SUB therefore uses an old value and gives the wrong result. This is a read-after-write hazard.

One solution is to delay the SUB by two cycles, so that it reads R6 after the write. These empty cycles are called pipeline bubbles or delay slots. The processor can detect the hazard and insert them automatically, which is a form of dynamic scheduling. The result is correct, but the wasted cycles increase CPI.

A better solution is often static scheduling. Before the program runs, the compiler moves independent instructions into the gap. For example, two MUL instructions that do not use R6 could be placed between the ADD and the SUB. The hazard is avoided and the cycles do useful work.

Static scheduling depends on finding enough independent instructions. When there are none, the processor must still wait.

**Key points:** definition, example with cycle numbers, wrong result, bubbles, dynamic vs static scheduling, effect on CPI, limitation.

## Discuss how processor design has changed since clock speeds stopped rising

For decades, processors became faster mainly through higher clock rates and smaller transistors. In the early 2000s clock rates levelled off at around 3 GHz, although the number of transistors on a chip kept growing.

The main cause was power. Higher clock rates and density increase power density, and the heat became too difficult to remove. Thinner, closer wires also slowed signals through RC delay, while memory remained much slower than the processor.

Designers had already used pipelining, superscalar execution and larger caches to do more in each cycle, but these were reaching diminishing returns. They therefore used the extra transistors to place several cores on one chip. Making a single core twice as complex improves performance by only about 1.4 times, while two cores can almost double it if the software can use both.

This condition is the main weakness of multicore, because some programs cannot easily be divided. More recently, designers have also added specialised units, such as GPUs, for highly parallel work. The trend is therefore towards parallelism and specialisation within a fixed power limit.

**Key points:** clock plateau, continued transistor growth, power, RC delay, memory latency, diminishing returns, multicore reasoning, dependence on software, future direction.

## Explain what a clock signal is and why a computer needs one

A clock signal is a binary signal that switches repeatedly between 0 and 1. The change from 0 to 1 is the rising edge, and the change from 1 to 0 is the falling edge. One complete repeat is a clock cycle, and the time it takes is the clock period. Frequency is the number of cycles per second, so f = 1/t. For example, a period of 10 ms gives a frequency of 100 Hz.

The clock synchronises events in the computer. In a von Neumann system, the CPU, memory and I/O devices share one system bus, which can carry only one transfer at a time. In a simple model, each transfer is given its own clock cycle. The CPU might fetch an instruction in one cycle and send data to an I/O device in the next. This stops transfers from overlapping and corrupting each other.

**Key points:** repeating binary signal, rising and falling edges, cycle and period, f = 1/t with an example, synchronisation, shared bus.

## Discuss how the trade-off between speed and complexity affects processor design

A more complex circuit can do more work, but it uses more gates. When gates are connected in series their delays add up, so the clock must run more slowly. For example, a circuit with a 5 ns delay can be clocked at 200 MHz, while one with a 13 ns delay is limited to about 77 MHz. More gates also use more power and produce more heat.

This trade-off is central to the RISC versus CISC debate. CISC processors provide complex instructions that each do more work, but many were rarely used effectively. RISC processors use a smaller set of simpler instructions, which allows simpler circuits and higher clock speeds. However, a RISC program may need more instructions.

Complexity does not always reduce speed. Circuits working in parallel add gates without lengthening the slowest path. Multicore processors apply this idea by placing several CPUs on one chip, although the benefit depends on how well the work can be divided.

Overall, extra complexity is worthwhile only when the additional work done outweighs the cost in clock speed, power and money.

**Key points:** gate delay limits the clock, numerical example, power and heat, RISC vs CISC, parallelism as the exception, multicore, judgement.

## Discuss how heat and power constraints influence processor design

A processor uses dynamic power when its transistors switch and static power whenever it is on. This power becomes heat, which must be removed. Smaller transistors use less power each, but designers fit more of them on a chip and run them faster, so power density has risen.

This limits performance. A phone or laptop can lose heat only slowly, so it may have to slow down even if the processor could run faster. In a server farm, cooling adds to the electricity bill.

Engineers must therefore trade performance against power, size and cost. Heatsinks and fans allow higher speeds but add bulk and expense. Lowering the clock rate reduces dynamic power, but static power remains. For example, a CPU with 20 W of static power and 2 W of dynamic power per MHz uses 220 W at 100 MHz, but 120 W at 50 MHz. Performance has halved, but power has not. Sleep modes help when there is little work, although entering and leaving them has a cost.

These limits have also changed processor design. Rather than relying on ever-higher clock rates, modern processors use several cores to do more work at a moderate speed. The best balance depends on the use: a phone favours efficiency, while a desktop computer can use more power for speed.

**Key points:** dynamic and static power, power density, effects on real systems, trade-offs, numerical example, move to multicore, judgement by use.

## Explain how increasing clock frequency can help and hinder performance, and how modern systems have adapted

A higher clock frequency gives more cycles per second. If instruction count and CPI stay the same, programs finish sooner.

However, a higher frequency does not guarantee better performance. A 5 GHz processor with a CPI of 2 has a peak of 2500 MIPS, while a 3 GHz processor with a CPI of 1 reaches 3000 MIPS. Higher frequency also increases dynamic power and heat, which may force the processor to slow down. Memory does not speed up with the processor, so more cycles are spent waiting for data.

Modern processors instead aim to do more in each cycle. Pipelining overlaps instructions, and superscalar processors start several at once. Branch prediction reduces the time lost at branches, and multicore processors run separate streams of work in parallel. Frequency scaling raises the clock when work is demanding and lowers it to save power.

These techniques have limits too. Dependencies between instructions restrict pipelining and superscalar execution, and multicore needs software that can be divided. Frequency is therefore useful, but only as one part of performance.

**Key points:** benefit of frequency, CPI example, heat, memory delay, techniques that do more per cycle, frequency scaling, limits of each, judgement.

## Explain branch prediction and speculative execution

Pipelined processors fetch the next instruction before the current one has finished. At a conditional branch, the next instruction depends on a result that is not yet known, so the processor would have to wait.

Branch prediction guesses the outcome so that fetching can continue. Static prediction uses a fixed rule. Dynamic prediction uses a branch history table of recent outcomes, so it adapts to the program and is usually more accurate. A wrong guess means the fetched instructions must be discarded.

The benefit depends on the hit rate. If a correct guess saves 2 cycles and a wrong one costs 2, an 80% hit rate saves an average of 1.2 cycles per branch. A 40% hit rate would lose 0.4 cycles.

Speculative execution goes further by executing instructions beyond the predicted branch. This can save more time, but a wrong guess costs more because the effects of those instructions must be undone.

**Key points:** why branches cause delay, static vs dynamic, branch history table, misprediction penalty, hit rate calculation, fetching vs executing.

## Explain why ARM has become dominant in embedded and mobile devices

ARM is a family of processor designs based on RISC principles. It uses relatively simple instructions, which allow small circuits and efficient pipelining. ARM processors can therefore perform well while using little power.

This matches what mobile and embedded devices need. Low power use extends battery life and reduces heat, which is important in a small case without a fan. A small die lowers the cost of each chip and leaves room for other functions, so ARM cores suit systems on a chip.

The business model is also important. ARM licenses its designs instead of making the chips itself. Many manufacturers can add an ARM core to a chip tailored to their own product. This has created a large range of compatible software and tools, which encourages further use.

By contrast, x86 was developed for general-purpose computers and must remain compatible with older software. It is strong in desktops and servers, but compactness and low power were not its original priorities. ARM's success therefore comes from both its technical efficiency and its licensing model.

**Key points:** RISC, power and heat, small die and cost, SoC, licensing, software support, comparison with x86, judgement.

## Explain how the needs of embedded systems have influenced processor design

An embedded system combines hardware and software to perform a dedicated function, often inside a larger product. Its needs differ from those of a desktop computer, and these have shaped processors such as ARM.

Many embedded devices run on batteries and are sold in large numbers, so power, size and cost matter more than maximum speed. This favours simple RISC cores and systems on a chip. Some must also respond to events within strict time limits, as in a car's braking system. This has led to real-time processors designed for predictable response.

As devices took on more demanding work, ARM added features while keeping power low. Later families gained caches, deeper pipelines, branch prediction and superscalar execution. ARM9E added DSP instructions, which help with audio and signal processing. Specialised hardware, such as ASICs and FPGAs, may be used where a standard processor is too slow.

Requirements vary widely, from a toaster to a medical pump, so no single processor suits them all. This explains why ARM offers separate designs for real-time, application and secure uses.

**Key points:** definition, low power, size and cost, real-time needs, features added over time, specialised hardware, variety of requirements.

## Using Amdahl's Law, discuss the challenges of relying on parallel processing

Parallel processing divides work between several processors. Amdahl's Law states that the speedup is limited by the part of the work that cannot be improved. If P is the proportion that can run in parallel, the maximum speedup is 1 / (1 - P). For n processors, the true speedup is 1 / ((1 - P) + P/n).

For example, if 80% of a program can run in parallel, two processors give a speedup of 1.67 and four give 2.5. With 1000 processors the speedup is only 4.98, because the maximum is 5. Adding processors therefore gives diminishing returns.

In practice, the result is usually lower. Processors must share data, wait for each other and compete for memory. Programs must also be written to divide the work, which can be difficult when one step depends on another.

This affects future design in several ways. Single-core speed remains important because it reduces the time spent on the serial part. Designers can combine a few fast cores with many efficient ones, and use GPUs for highly parallel tasks. Faster links between cores and memory also reduce overheads.

Amdahl's Law assumes a fixed problem size. Larger problems, such as detailed weather simulations, often have a greater parallel part, so many processors can still be worthwhile. Parallel processing is therefore powerful, but only when the workload suits it.

**Key points:** maximum and true speedup with terms defined, numerical example, overheads, software difficulty, design consequences, fixed problem size, judgement.

## Recommend a processor for a database server

| | Processor X | Processor Y |
| --- | --- | --- |
| Cores | 8 | 32 |
| Boost clock | 5.5 GHz | 3.7 GHz |
| L3 cache | 32 MB | 128 MB |
| Memory channels | 2 | 8 |
| TDP | 120 W | 250 W |

I recommend Processor Y. A database server handles many requests at once, and these can be spread across its 32 cores. Databases also access large amounts of data, so the larger cache should reduce trips to main memory, while the extra memory channels provide more bandwidth.

Processor X has a higher clock rate and may complete a single demanding query sooner. It would also be easier to cool. It would be the better choice for a lightly loaded server or mostly single-threaded work. Benchmarks using a similar database workload should be checked before making a final decision.

**Key points:** clear recommendation, needs of the workload, specifications linked to those needs, trade-offs, when the other choice would win, benchmark evidence.

**To reuse this structure:** state the choice, describe the workload, link each specification to it, then give the trade-off.
