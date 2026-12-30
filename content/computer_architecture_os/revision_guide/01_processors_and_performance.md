# 1. Processors and Performance

## Von Neumann architecture

- CPU, memory and I/O are joined by a **system bus**. Instructions and data share one memory.
- **Stored program:** instructions are held in memory like data, so changing the program does not mean changing the hardware.
- **Bottleneck:** instructions and data share a path to memory, so the CPU often waits.
- **Harvard** has separate instruction and data memories. It allows both to be accessed at once, but is more complex and less flexible.
- **Modern CPUs mix both:** separate L1 caches, one shared main memory.

| Reduces the bottleneck | Trade-off |
| --- | --- |
| Cache | Chip area. Little help if data is not reused |
| Split instruction and data cache | More hardware, and main memory is still shared |
| Prefetching | Wrong guesses waste bandwidth |
| Wider or faster memory | Cost and power. Latency may not improve |
| More cores | Compete for the same memory |

**Detail:** [Von Neumann](../week_1_discovering_computer_architecture/content.md#von-neumann-architecture) · [Model essay](../week_1_discovering_computer_architecture/example_answers.md#von-neumann-essay-practice-exam)

## How instructions run

- **Cycle:** fetch, decode, read registers, execute, write back.
- **Clock:** synchronises the steps. The slowest path sets the maximum rate.
- **CPU time** depends on instruction count, CPI and clock rate. **GHz alone does not show which CPU is faster.**

**Detail:** [Fetch-decode-execute](../week_1_discovering_computer_architecture/content.md#fetch-decode-execute-cycle) · [Performance](../week_1_discovering_computer_architecture/content.md#what-defines-performance) · [Reading machine code](../week_1_discovering_computer_architecture/content.md#machine-code-programs)

## Doing more at once

| Method | Idea | Limit |
| --- | --- | --- |
| **Pipelining** | Overlap the steps of several instructions. Best CPI is 1 | Hazards, uneven stages, register delay |
| **Superscalar** | Start several instructions per cycle. CPI can be below 1 | Needs independent instructions and more hardware |
| **Branch prediction** | Guess the branch and fetch ahead | Wrong guesses waste work |
| **Speculative execution** | Run instructions before the branch is known | Larger penalty, and [security risks](09_security.md) |
| **Multicore** | Several CPUs on one chip | Serial code and shared memory |
| **GPU** | Same operation on lots of data | Poor for work with many branches |

- **Pipelining improves throughput, not latency.** Each instruction may take slightly longer.
- **Data hazard:** an instruction needs a result that is not ready. Add bubbles or reorder the code.

**Detail:** [Beating the performance barrier](../week_1_discovering_computer_architecture/content.md#beating-the-performance-barrier)

## Power and heat

- **Total power = static + dynamic.** Dynamic power rises with clock rate. All of it becomes heat.
- Clock rates levelled off in the early 2000s because of heat, so designers added cores.

**Detail:** [Power and heat](../week_1_discovering_computer_architecture/content.md#power-and-heat)

## Amdahl's Law

- The part you **cannot** improve limits the total speedup.
- If 80% can be improved, the maximum speedup is **5 times**, however many processors you add.
- Real results are lower because of communication and shared memory.

**Detail:** [Amdahl's Law](../week_1_discovering_computer_architecture/content.md#amdahls-law)

## Types of computer

- **General-purpose:** flexible and affordable, but rarely the best at one job.
- **Embedded:** built into a product for one job. Cost, power, size and reliability matter most.
- **Mainframe:** many users at once. **Supercomputer:** one huge task, quickly.
- **Real-time** means predictable, not just fast.
- **ARM** (RISC) favours low power. **x86** (CISC) favours performance and running older software.

**Detail:** [Types of computer](../week_1_discovering_computer_architecture/content.md#types-of-computer)
