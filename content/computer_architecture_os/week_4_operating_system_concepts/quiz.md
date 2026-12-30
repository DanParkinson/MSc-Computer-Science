# Week 4 - Quiz Questions

Questions set by the module, with the correct answers only.

## Operating Systems (4.2.3)

### In what order do the OS kernel, BIOS and boot-sector code run after power-on?

BIOS, then boot-sector code, then OS kernel.

### What is the name of the program in non-volatile memory that the CPU runs immediately after power-on?

BIOS.

### When a user application wants to use hardware, which layer does it communicate with first, before the device drivers?

The OS kernel.

### What are the two main categories of operating system by user interaction?

Command line and graphical operating systems.

## Task Management: Pre-emptive Scheduling (4.3.4)

### 80 tasks each receive 15 ms of CPU time every 2000 ms. What percentage of CPU time does each task receive?

**0.75%.** 15 / 2000 = 0.0075.

### 40 tasks have a 25 ms time slice each, and a context switch takes 5 ms. What percentage of total CPU time is spent on context switching?

**16.7%.** Each turn takes 25 + 5 = 30 ms, and 5 / 30 = 0.167.

This treats the switch as extra to the slice, as the textbook does. If the 25 ms already included the switch, it would be 5 / 25 = 20%.

### 100 tasks each need a 5 ms switch. 50 yield immediately, and the other 50 then run for 20 ms. How long is one full cycle?

**1500 ms.** (50 × 5) + (50 × 25) = 250 + 1250.

### What is the most likely effect of half the tasks yielding immediately after the context switch?

It reduces the total cycle time, which increases the CPU time share of each active task.

## Process Parallelism (4.4.3)

### What is the benefit of Hyperthreading?

It allows threads to be executed more efficiently.

### A system changes from switching tasks every 10 ms to every 1 ms. What happens to performance?

Context switching overhead increases, which reduces overall efficiency.

### How many processors can a multiprocessor system have?

More than one.

### In a multiprocessor system using multithreading, can each process be allocated to a separate CPU?

Yes. Each CPU can then switch between the threads of its own process.

## Week 4 Review (4.6)

### How does the CPU know how to read the disk immediately after power-on?

From the boot sector.

### What is the name for a multiprocessor system in which the CPUs can share data?

Shared memory architecture.

### Which component is the first abstraction layer between applications and hardware?

The OS kernel.

### Why are abstraction layers important in operating systems?

They allow software to work without depending on the details of the hardware.

### What best describes pre-emptive scheduling?

The scheduler can interrupt a running task to run another one.

### In pre-emptive scheduling, what determines when a process is interrupted?

The scheduler's decision, based on priority or time slice.

### What is a possible drawback of pre-emptive scheduling?

It can cause starvation of low-priority processes.

### What is process parallelism?

Executing several processes at the same time on multiple CPUs or cores.

### What is a major benefit of process parallelism in multiprocessor systems?

Better performance, because several tasks run at the same time.

### What is a key challenge of process parallelism?

Managing shared resources and avoiding race conditions.
