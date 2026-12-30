# Week 1 - Key Takeaways

The short version for quick revision. Follow the links for detail.

## Lesson 1: The Fundamentals

### Module takeaways

- **Units:** kilo, mega and giga describe storage, speed and data rates. Memory uses binary units (powers of 1024). Data rates, disk storage and Hz use decimal (powers of 1000). [More](content.md#units)
- **Von Neumann model:** a CPU, memory and I/O joined by a system bus, with instructions and data in the same memory. Most modern computers are based on it. [More](content.md#von-neumann-architecture)
- **Von Neumann bottleneck:** instructions and data share one bus, so they cannot be transferred at the same time. [More](content.md#von-neumann-bottleneck)
- **Hardware and software:** a complete system needs both. Source code is translated into machine code, which the CPU fetches from memory and runs. [More](content.md#software)
- **Evolution of computing:** machines moved from mechanical calculators to digital electronics, gaining speed and efficiency. [More](content.md#technology)
- **Technology milestones:** vacuum tubes → transistors → integrated circuits. Each step was faster, smaller, cheaper and more reliable. [More](content.md#technology)

### Also know

- **Building blocks:** transistors → logic gates → circuits → CPU. [More](content.md#logic-gates)
- **Clock:** synchronises events. Frequency = 1 / period. [More](content.md#clock-signal)

## Lesson 2: Processors

### Module takeaways

- **Speed vs complexity:** more gates in series mean more delay and a slower clock. Added complexity is worthwhile only if the extra work done outweighs this. [More](content.md#speed-vs-complexity)
- **Heat and power:** total power = static + dynamic. Dynamic power rises with clock rate, and all of it becomes heat, which limits how fast a chip can run. [More](content.md#power-and-heat)
- **Clock and frequency:** CPU time = instruction count × CPI ÷ clock rate. GHz alone does not tell you which CPU is faster, so compare them on the real workload. [More](content.md#what-defines-performance)
- **Beating performance limits:** do more at once instead of only raising the clock rate. The main methods are pipelining, superscalar, branch prediction and multicore. [More](content.md#beating-the-performance-barrier)
- **Inside the CPU:** each instruction runs as a microsequence of smaller steps: fetch, decode, read registers, execute, write back. [More](content.md#micro-instructions-and-microsequences)
- **Instruction execution:** pipelining overlaps these steps so that, ideally, one instruction finishes every cycle (CPI = 1). It improves throughput, not the time each instruction takes. [More](content.md#pipelining)

### Also know

- **Data hazard:** an instruction reads a register before an earlier one has written it. Fix it with bubbles, which raise CPI, or by moving independent instructions into the gap. [More](content.md#data-hazards)
- **Branches:** the CPU predicts which way a branch will go. A wrong guess wastes the work already fetched. [More](content.md#branch-prediction)
- **Superscalar vs pipelining:** pipelining overlaps instructions. Superscalar starts several in the same cycle, so CPI can fall below 1. [More](content.md#superscalar)
- **Memory:** a fast CPU is wasted if it spends its time waiting for memory. [More](content.md#memory-vs-core-cpu)
- **Trend:** clock rates levelled off in the early 2000s because of power and heat, so designers added more cores. [More](content.md#processor-trends)
- **Machine code:** the destination register comes last. `SUB Rx, Ry, Rz` gives y - x, but `DIV Rx, Ry, Rz` gives x / y. [More](content.md#instruction-reference)

## Lesson 3: Computers Everywhere

### Module takeaways

- **General-purpose computers:** handle a wide range of tasks at a reasonable cost, but are rarely the best at any one. Smartphones count as general-purpose. [More](content.md#general-purpose-vs-application-specific)
- **Forms of computing:** mobile, embedded, mainframe and supercomputer. A mainframe serves many users at once, while a supercomputer finishes one huge task quickly. [More](content.md#main-types)
- **Emerging technologies:** IoT devices collect, process and exchange data. Wearables and implantables need tiny, very low-power processors. [More](content.md#main-types)
- **Amdahl's Law:** the part that cannot be improved limits the speedup. Maximum = 1 / (1 - P). For n processors, true speedup = 1 / ((1 - P) + P/n). [More](content.md#amdahls-law)
- **Embedded systems:** hardware and software built into a product for a dedicated function, such as car brakes or a medical pump. Priorities are usually cost, power, size and reliability. [More](content.md#embedded-systems)
- **ARM:** a RISC-based design that dominates embedded and mobile devices. It is power efficient, small and scales from simple controllers to phones, and ARM licenses its designs to many manufacturers. [More](content.md#arm-vs-x86)

### Also know

- **Real-time:** responds within a strict time limit. This means predictable, not just fast. [More](content.md#safety-critical-and-real-time-systems)
- **Safety-critical:** failure is not acceptable, so the system needs fault tolerance and fast recovery. [More](content.md#safety-critical-and-real-time-systems)
- **Processor families:** match the processor to the job, such as a DSP for signals, a GPU for parallel work or an AI accelerator for neural networks. [More](content.md#main-types)
- **System on a chip (SoC):** the CPU and many other functions on one chip, saving space and power. [More](content.md#main-types)
- **ARM vs x86:** ARM is RISC and favours low power. x86 is CISC and favours performance and backward compatibility. [More](content.md#arm-vs-x86)
