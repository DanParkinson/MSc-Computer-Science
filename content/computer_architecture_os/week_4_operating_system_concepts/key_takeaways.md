# Week 4 - Key Takeaways

The short version for quick revision. Follow the links for detail.

## Lesson 1: Operating System Concepts

### Module takeaways

- **OS as interface:** the operating system sits between hardware and software. It hides hardware differences and shares resources. [More](content.md#operating-system)
- **OS vs bare metal:** bare-metal software runs directly on the hardware. It is fast and predictable, but has no built-in protection or multitasking. [More](content.md#bare-metal-systems)
- **Kernel:** the core of the OS. It manages CPU time, memory, devices, permissions and faults. [More](content.md#kernel)
- **System calls:** programs ask the kernel for services through controlled entry points, which switch the CPU to kernel mode. [More](content.md#system-calls)
- **Exceptional control flow:** interrupts come from devices, traps are deliberate, faults may be fixed, and aborts are fatal. [More](content.md#four-classes-of-exception)
- **OS vs language exceptions:** OS exceptions involve hardware and the kernel. Java or C++ exceptions are handled inside the program. [More](content.md#operating-system-vs-language-exceptions)

### Also know

- **Abstraction:** programs use one interface for many devices, and drivers handle the differences. [More](content.md#abstraction)
- **User and kernel mode:** applications have limited rights, while the kernel has full access. [More](content.md#user-mode-and-kernel-mode)
- **Boot order:** BIOS, boot sector, kernel, login. [More](content.md#boot-process)
- **After an exception:** interrupts and traps go to the next instruction, a fixed fault repeats the same one, and an abort never returns. [More](content.md#four-classes-of-exception)
- **Process vs thread:** a process is a running program. A thread is a path of execution inside it. [More](content.md#processes-threads-and-multitasking)
- **Real-time OS:** predictable rather than simply fast. [More](content.md#real-time-operating-systems)

## Lesson 2: Workload Management

### Module takeaways

- **Process management:** each process has a unique process ID (PID). Its process control block (PCB) stores its state, priority and saved CPU data. [More](content.md#process-id-and-process-control-block)
- **Scheduling and priority:** a timer lets the scheduler stop a running task. Queues and priorities decide which runs next. [More](content.md#task-scheduling)
- **Thread models:** user-level threads are managed by the program and kernel-level threads by the OS. Most systems prefer kernel-level, because it is consistent. [More](content.md#user-level-and-kernel-level-threads)
- **Event handling:** interrupts let tasks sleep until a device is ready. Polling is predictable but wastes CPU time. [More](content.md#interrupts-and-polling-in-scheduling)
- **Thread safety and reentrancy:** thread-safe functions work correctly with several threads. Reentrant functions do so without using any shared data. [More](content.md#thread-safety)

### Also know

- **Time slice trade-off:** short slices are responsive, while long slices waste less time on switching. [More](content.md#choosing-the-time-slice)
- **Yielding:** each active task's share rises, but overall useful utilisation falls when compared with every task being active. [More](content.md#yielding)
- **I/O wait queue:** removes waiting tasks from the rotation, so they cause no wasted switches. [More](content.md#scheduling-queues)
- **Process vs thread memory:** processes have private memory, while threads in a process share it. [More](content.md#process-vs-thread)
- **Race condition:** the result depends on which thread gets there first. A mutex prevents it but adds waiting. [More](content.md#race-conditions)
- **Priority risk:** low-priority tasks may never run, which is called starvation. [More](content.md#task-priority)
- **Calculations:** cycle time, CPU share, frequency and utilisation. [More](equations.md#round-robin-scheduling)

## Lesson 3: Further Workload Management

### Module takeaways

- **Uniprocessor multithreading:** one CPU switches quickly between threads. This feels parallel, but only one runs at a time. [More](content.md#process-parallelism)
- **Multiprocessor systems:** work is spread across several CPUs, giving true parallelism. [More](content.md#multiprocessor-and-multicore-systems)
- **Multicore and SMT:** multicore puts several CPUs on one chip. SMT, or Hyperthreading, lets one core work on several threads with less switching. [More](content.md#smt-and-hyperthreading)
- **POSIX threads:** the standard way for C programs to create and manage threads. [More](content.md#posix-threads)
- **Joinable vs detached:** joinable threads keep their memory until joined. Detached threads free it automatically. [More](content.md#joinable-and-detached-threads)

### Also know

- **Why multicore:** finding more parallel instructions in one thread gave small gains for a lot of power. [More](content.md#why-designers-moved-to-multicore)
- **Shared memory:** cores compete for memory, may hold old copies and can cause race conditions. [More](content.md#shared-memory-problems)
- **Switching overhead:** SMT makes changing threads cheaper. Multicore only gives each core fewer tasks. [More](content.md#do-they-reduce-switching-overhead)
- **Limits:** twice the cores does not mean twice the performance. [More](content.md#limits-on-performance)
- **Memory leaks:** every thread should be joined or detached. [More](content.md#joinable-and-detached-threads)
