# Week 4 - Example Answers

Practice questions based on the module's topics unless marked otherwise. For how to pick up marks, see [Practice exam](../practice_exam.md#how-to-pick-up-marks).

## Contents

- [Round-robin scheduling essay (practice exam)](#round-robin-scheduling-essay-practice-exam)
- [Multicore and SMT for a web server (exam style)](#multicore-and-smt-for-a-web-server-exam-style)
- [How multicore and Hyperthreading affect switching overhead](#how-multicore-and-hyperthreading-affect-switching-overhead)
- [How uniprocessor and multiprocessor designs affect the operating system](#how-uniprocessor-and-multiprocessor-designs-affect-the-operating-system)
- [Joinable vs detached threads](#joinable-vs-detached-threads)
- [Pre-emptive scheduling, responsiveness and fairness](#pre-emptive-scheduling-responsiveness-and-fairness)
- [Interrupts vs polling in a real-time system](#interrupts-vs-polling-in-a-real-time-system)
- [User-level vs kernel-level threads](#user-level-vs-kernel-level-threads)
- [Thread safety vs reentrancy](#thread-safety-vs-reentrancy)
- [Library functions in multithreaded programs](#library-functions-in-multithreaded-programs)
- [The role of the kernel (exam style)](#the-role-of-the-kernel-exam-style)
- [How abstraction helps users and programmers](#how-abstraction-helps-users-and-programmers)
- [How system calls allow safe access to the kernel](#how-system-calls-allow-safe-access-to-the-kernel)
- [Interrupts, traps, faults and aborts](#interrupts-traps-faults-and-aborts)
- [General-purpose vs real-time operating systems](#general-purpose-vs-real-time-operating-systems)
- [What happens when a computer boots](#what-happens-when-a-computer-boots)

## Round-robin scheduling essay (practice exam)

**Source:** practice exam, question 5. A single core manages 80 tasks. Each active task gets 16 ms of useful time plus 4 ms of switching overhead. In the second scenario, 40 tasks yield immediately and use only the 4 ms. Part (d) should be 150-200 words.

**(a) Calculate the cycle time and useful percentage when all 80 tasks are active.**

- Time per task = useful time + overhead = 16 + 4 = 20 ms
- Cycle time = 80 × 20 = **1600 ms**
- Useful time = 80 × 16 = 1280 ms
- Useful percentage = 1280 / 1600 × 100 = **80%**
- Check: overhead = 80 × 4 = 320 ms, and 1280 + 320 = 1600 ms

**(b) Find one task's CPU share, repeat interval and frequency.**

- CPU share = 16 / 1600 × 100 = **1%**
- Repeat interval = 1600 / 1000 = **1.6 s**
- Frequency = 1 / 1.6 = **0.625 Hz**

**(c) Analyse the change when 40 tasks yield.**

- Active tasks = 40 × 20 = 800 ms
- Yielding tasks = 40 × 4 = 160 ms
- Cycle time = 800 + 160 = **960 ms** = 0.96 s
- Share per active task = 16 / 960 × 100 = **1.67%**
- Frequency = 1 / 0.96 = **1.04 Hz**
- Useful utilisation = (40 × 16) / 960 × 100 = 640 / 960 × 100 = **66.7%**

The cycle is 40% shorter, so each active task runs more often and gets a larger share. However, all 80 switches still take place, costing 320 ms. This overhead was 20% of the first cycle but is 33.3% of the second, so overall useful utilisation falls.

**(d) Critically evaluate yielding and switching overhead, and justify two improvements.**

Yielding improves responsiveness. The interval between turns falls from 1.6 s to 0.96 s, and each active task's CPU share rises from 1% to 1.67%. However, that share describes one task. Overall useful utilisation counts all useful work, and it falls from 80% to 66.7% because yielding tasks still cause switches. Yielding is still better than letting idle tasks waste their full slices.

The first improvement is an I/O wait queue. Waiting tasks leave the ready queue until an interrupt shows they can continue. With only 40 ready tasks, the cycle becomes 800 ms, share rises to 2% and utilisation returns to 80%. The cost is a more complex scheduler, and a woken task must still wait its turn.

The second is a longer time slice. Combined with the wait queue, a 36 ms slice raises utilisation to 90%, but the interval returns to 1.6 s. This suits long calculations, but is unfair to interactive tasks that need only a brief turn.

I would add the wait queue first, because it improves both responsiveness and efficiency. The slice should be lengthened only if throughput matters more than response time.

**Key points:** effects linked to the calculated figures, one task's share separated from overall utilisation, two justified improvements, trade-offs in responsiveness, overhead and fairness, clear judgement.

**Checking the improvements:** wait queue: 40 × 20 = 800 ms, 16 / 800 = 2%, 640 / 800 = 80%. Longer slice: 40 × (36 + 4) = 1600 ms, (40 × 36) / 1600 = 90%.

## Multicore and SMT for a web server (exam style)

A company runs a web server on a single-core processor. It handles many customer requests at once, and most of them wait for a database.

**(a) Explain how the single core appears to handle many requests at once.**

Each request can be handled by a thread. The scheduler gives each ready thread a short time slice, then performs a context switch to the next. This happens so quickly that requests seem to run together, but only one thread runs at any moment. While a thread waits for the database, others can use the CPU.

**(b) Critically analyse how multicore and SMT would improve performance.**

A multicore processor runs threads on separate cores at the same time. This suits the server because customer requests are mostly independent, so they are easy to divide. Each core also has fewer threads to switch between, although each switch costs the same as before.

SMT improves the use of each core. The core holds the state of several threads, so when one is stalled waiting for main memory, another can use the calculation units. This happens without a full context switch. Its gain is smaller, because the threads share one set of hardware. Waiting for the database takes much longer than waiting for memory, so the scheduler still handles that by moving the thread to a wait queue.

**(c) Critically evaluate the limits, and recommend an approach.**

Performance will not rise in line with the number of cores. All cores share the same memory and I/O, so they may compete for bandwidth. Private caches reduce this, but the hardware must then keep the copies coherent. Threads that update the same record, such as the stock level of a product, also need locks. These prevent race conditions but make other threads wait.

The database itself may be the real bottleneck. If so, a faster processor will only create more waiting requests.

I would choose a multicore processor, because independent requests can use true parallelism. SMT is a useful addition if tests show a gain, but it should not replace extra cores. The company should first measure whether the CPU or the database limits performance.

**Key points:** apparent vs true parallelism, independent requests, SMT and stalled threads, shared memory, coherency and locks, real bottleneck, justified choice.

## How multicore and Hyperthreading affect switching overhead

On a single core, the scheduler must save one task's state and load another's at every context switch. This takes tens or hundreds of clock cycles and does no useful program work. Switching more often improves responsiveness but wastes more time.

Hyperthreading reduces this cost directly. The core keeps the state of two or more threads in hardware at once. If one thread is waiting for memory, another can continue immediately, because its registers do not need to be loaded. This also makes better use of the calculation units.

Multicore works differently. It does not make an individual switch faster. Instead, it spreads the tasks, so each core has a shorter queue. If the number of active tasks is no greater than the number of cores, very few switches may be needed.

Both have limits. A normal computer has far more threads than its hardware can hold, so context switches continue. Hyperthreads compete for one core's resources, while cores compete for shared memory. Moving a task to another core can also be costly, because its data may not be in that core's cache.

Hyperthreading is therefore better at hiding short stalls, while multicore gives the larger gain for tasks that can truly run in parallel. Used together, they reduce the effect of switching without removing it.

**Key points:** source of the overhead, state held in hardware, shorter queues, each switch no cheaper on multicore, competition for resources, judgement.

## How uniprocessor and multiprocessor designs affect the operating system

On a uniprocessor, only one thread runs at any moment. The operating system needs one scheduling queue, and all memory accesses come from one CPU. This makes shared data easier to manage, although races can still occur when a thread is interrupted halfway through a change. The limit is performance, because all tasks share one processor.

A multiprocessor allows true parallelism, but makes the operating system more complex. The scheduler must decide where a task runs as well as when. If it keeps tasks on the same CPU, they can reuse data in that CPU's cache, but some CPUs may become overloaded. Moving tasks balances the work, but their data must be loaded again.

The kernel must also protect its own data, since it may be running on several CPUs at once. Locks prevent conflicting changes, but too much locking makes CPUs wait and reduces the benefit of having several. Hardware must also keep cached copies of shared memory coherent.

A uniprocessor suits a small embedded device, where low cost and predictable timing matter most. A multiprocessor suits a server with many independent tasks. The extra complexity is worthwhile only when the workload can use the additional processors.

**Key points:** one vs several queues, where to run a task, cache reuse vs balance, kernel locks, coherency, performance limits, judgement by workload.

## Joinable vs detached threads

A thread uses memory, such as its stack, which must be freed when it finishes. Joinable and detached threads differ in how this happens.

A joinable thread keeps its memory until another thread joins it. Joining also waits for the thread to finish and collects its result. This suits a program that divides a large calculation between four threads and then adds the four answers. The join makes sure that every answer is ready before the total is calculated.

The risk is a resource leak. If a program creates joinable threads and never joins them, their memory is not released. A server that runs for months could slowly run out. Joining also makes the caller wait, which reduces concurrency if done at the wrong time.

A detached thread releases its memory automatically when it ends. This suits a web server, where each request is independent and nothing needs to wait for the result. However, other threads cannot join it, so they have no built-in way to know when it has finished. If they use its data too early, or free data that it still needs, errors can occur.

Programmers should use joinable threads when they need a result or must wait for the work, and detached threads for independent work. In either case, every thread should be joined or detached.

**Key points:** when memory is freed, waiting and results, memory leaks, synchronisation errors, example of each, judgement by purpose.

## Pre-emptive scheduling, responsiveness and fairness

Pre-emptive scheduling lets the operating system stop a running task and give the CPU to another. A timer interrupts the CPU at regular intervals, so the scheduler always regains control.

This improves responsiveness because no task can hold the CPU indefinitely. In a non-pre-emptive system, one program stuck in a loop could freeze everything else. With pre-emption, a user can still type or close the faulty program. An urgent task can also interrupt a less important one.

Fairness is harder. Round-robin gives every task an equal slice, but tasks do not have equal needs. A video call needs regular attention, while a backup can wait. Adding priorities helps the video call, but a constant flow of important tasks could prevent the backup from ever running. This is called starvation. Slowly raising the priority of waiting tasks reduces the problem.

Pre-emption also has a cost. Each context switch saves one task's state and loads another's, without doing useful work. Short slices feel responsive but switch more often, while long slices are efficient but increase waiting.

Pre-emptive scheduling is the right choice for general-purpose computers, where programs cannot be trusted to give up the CPU. It works best with priorities, protection against starvation and a slice length suited to the workload.

**Key points:** timer interrupt, comparison with non-pre-emptive scheduling, equal vs fair, priority and starvation, slice length and overhead, judgement.

## Interrupts vs polling in a real-time system

With polling, a task repeatedly checks whether a device is ready. With interrupts, the device signals the CPU when an event happens.

Interrupts normally use the CPU better. A task waiting 10 ms for a disk can sleep in an I/O wait queue while other tasks run. When the transfer finishes, an interrupt moves it back to the ready queue. With polling, the same task would use many turns just to learn that the disk is not ready.

A real-time system must also meet deadlines, so predictability matters as much as efficiency. Interrupts respond quickly to rare, urgent events, such as a collision sensor. However, they can arrive at any moment, and a burst of them may delay other critical work. Polling at fixed times has a known cost, which makes timing easier to prove. Its weakness is delay: with a check every 10 ms, an event could wait almost 10 ms to be noticed.

The choice depends on the event. Urgent and rare events suit interrupts, provided that the handler is short and the maximum interrupt rate is known. Regular sensor readings suit polling, if the interval is shorter than the deadline allows. Many real-time systems should therefore use both.

**Key points:** both defined, CPU use, wait queue, response time vs predictability, polling delay, examples, judgement by event type.

## User-level vs kernel-level threads

Threads let parts of one program run concurrently. A game, for example, can play music while moving a character. The two models differ in who manages these threads.

With user-level threads, the program contains its own scheduler. This gives the programmer full control, so the policy can be designed for that program. The kernel sees only the process, however, and cannot tell how many threads it contains or how urgent they are. Each program may also behave differently, which makes the whole system harder to balance.

With kernel-level threads, the program asks the operating system to create threads through an API. The kernel then schedules them all using one policy. This is consistent, takes account of priorities and removes work from the programmer. The disadvantage is less freedom, because the program must accept the kernel's rules, which vary between operating systems.

Kernel-level threads are the better choice for general-purpose computers, where many unrelated programs must share the CPU fairly. User-level threads may still suit a specialised program that needs an unusual scheduling policy and can accept the extra development work.

**Key points:** who schedules, visibility to the kernel, custom vs consistent policy, API, fairness, judgement by use.

## Thread safety vs reentrancy

A function is thread-safe if it gives correct results when several threads call it at the same time. A reentrant function goes further: it uses no shared data at all during those calls. Every reentrant function is therefore thread-safe, but a thread-safe function may not be reentrant.

A shared counter shows the difference. If two threads read the value 5 and each write back 6, one update is lost. This is a race condition. A lock makes the function thread-safe by allowing one thread in at a time, but it still uses shared data, so it is not reentrant. A reentrant design would give each thread its own counter.

The distinction affects performance and design. Locks are often easy to add without changing the code that calls the function, but threads must wait for each other. Reentrant functions avoid this delay, but the caller may need to supply storage. If that storage is passed by pointer, each thread must also use its own, or the problem returns.

Reentrant functions are preferable where threads do not need to share data. Some programs must share, such as a booking system with one record of free seats. In that case, locking is necessary, and the locked section should be kept short.

**Key points:** both defined, subset relationship, race example, locks vs no shared data, performance, caller's responsibility, judgement.

## Library functions in multithreaded programs

Library functions save time, but some were written before threads were common. Using these from several threads can produce wrong results that appear only occasionally, which makes them difficult to find.

One risk is stored state. The C function `rand` uses the result of its last call to produce the next, so calls from different threads affect each other. Another risk is shared results. The function `ctime` returns a pointer to one shared memory area, so a second thread can overwrite the answer before the first has read it.

The best solution is a reentrant version, such as `rand_r` or `ctime_r`, because it avoids shared data and needs no locks. The programmer must change each call to supply storage, which could take time in a large program.

If there is no such version, lock-and-copy can help. The program locks a mutex, calls the function, copies the result to private memory and unlocks. This leaves the library unchanged, but adds waiting and copying. It does not work for functions such as `rand`, where the problem is the stored state itself.

Programmers should therefore check the documentation first, choose reentrant versions where possible, and keep lock-and-copy for the remaining cases.

**Key points:** hidden shared state, overwritten results, example of each, reentrant versions, lock-and-copy and its limits, judgement.

## The role of the kernel (exam style)

**(a) Explain the role of the operating system kernel.**

The kernel is the central part of the operating system and stays in memory while the computer runs. It controls access to hardware, gives memory to programs, shares CPU time between them and responds to devices. It also enforces user permissions and deals with faults. Applications use these services through system calls rather than controlling the hardware themselves.

**(b) Critically analyse why applications should not access hardware directly.**

Direct access would create problems of reliability, security and compatibility. Two programs could send conflicting commands to the same disk and corrupt its data. A faulty or harmful program could read another program's memory. Each developer would also need to support every type of device.

The kernel prevents this by providing one controlled route. Applications run in user mode, where dangerous instructions are not allowed. When they need a service, a system call switches to kernel mode, and the kernel can check the request first. This matters most on systems that run software from many sources or serve several users.

**(c) Critically evaluate the costs of this approach.**

Each system call takes longer than a normal function call, because the processor must save its state, enter the kernel and return. The cost is small for one large file read, but significant when a program makes many tiny requests. Grouping requests reduces it.

The kernel is also a single point of failure. It has full control, so a faulty driver running with kernel access could crash the whole system. Limiting drivers to trusted sources reduces this risk, but does not remove it.

For general-purpose computers, the protection and compatibility are well worth the overhead. A small embedded device that runs one trusted program may reasonably use bare metal instead, gaining speed and predictable timing but losing this protection.

**Key points:** main kernel jobs, user and kernel mode, conflict, security and compatibility, cost of system calls, kernel faults, judgement by type of system.

## How abstraction helps users and programmers

Abstraction hides the details of different hardware behind a consistent interface. The kernel and device drivers provide this in an operating system.

Programmers benefit because they can write one version of an application. A program asks the kernel to open a file, and the correct driver handles the hard disk, SSD or USB stick. Without this, developers would have to support thousands of hardware combinations.

Users benefit because applications behave in a familiar way on different computers. They can also replace a disk or add a new device without changing their software, provided that a suitable driver exists.

There are costs. Each layer adds some delay, and a general interface may not offer every feature of a specialised device. A virtual reality headset, for example, may need its own driver and software. The system also depends on driver quality, since a faulty one can make the computer unstable.

These costs are usually minor compared with the savings in development and maintenance. Abstraction is therefore the right choice for general computing, while systems with strict timing may need more direct control.

**Key points:** definition, role of kernel and drivers, benefit to both groups, file example, overhead and driver problems, judgement.

## How system calls allow safe access to the kernel

A system call is a program's request for a kernel service, such as reading a file or creating a process. The program places the call number and arguments in registers and runs a special instruction. This causes a trap, which switches the processor from user mode to kernel mode. The kernel carries out the request and returns the result, and the program continues with its next instruction.

This is safe because programs can enter the kernel only at fixed points. They cannot choose any kernel code to run. The kernel can check the arguments and the user's permissions, then refuse an invalid request. It also uses its own stack, so the program cannot interfere with its work.

It is effective because every program uses the same interface. Library functions make it easier still by preparing the call for the programmer.

The main drawback is the time needed to change modes. A program that reads a file one byte at a time could spend much of its time entering and leaving the kernel. Reading larger blocks reduces the number of calls. Security also depends on the kernel checking every request correctly.

System calls therefore offer a good balance: a small cost per request in return for protection and a consistent interface.

**Key points:** trap mechanism, change of mode, fixed entry points, checks, wrapper functions, overhead and how to reduce it, judgement.

## Interrupts, traps, faults and aborts

An exception is a sudden change in control flow in response to an event. The processor saves its state and uses an exception table to find the correct handler, which runs in kernel mode.

Interrupts come from devices outside the processor, such as a disk reporting that a transfer has finished. They are asynchronous, because the running instruction did not cause them. The other three are synchronous. A trap is deliberate, as in a system call. After either an interrupt or a trap, the program continues with its next instruction.

A fault is an error that may be fixable. In a page fault, the handler loads missing data from disk and repeats the instruction. If a fault cannot be fixed, the program ends. An abort is caused by a fatal error, such as damaged memory, and never returns to the program.

These differ from exceptions in Java or C++. Language exceptions are handled inside the program and run in user mode. OS-level exceptions involve hardware and the kernel, and may affect the whole system. The distinction matters because a program can deal with invalid input itself, but must not be trusted to manage a disk or another program's memory.

Together, these mechanisms let a computer respond to devices, provide services and recover from some errors. Their cost is that each one interrupts normal work, so very frequent exceptions reduce performance.

**Key points:** four classes, cause and return behaviour, synchronous vs asynchronous, page fault example, comparison with language exceptions, overhead.

## General-purpose vs real-time operating systems

A general-purpose operating system, such as Windows or Linux, supports many applications and devices. It aims for good average performance and shares resources fairly. This suits a desktop, where a short delay is annoying but not dangerous.

A real-time operating system is designed for predictable timing. In a car's emergency braking system, the correct action is useless if it happens too late. The system must guarantee that critical work finishes before its deadline and that it can recover from a fault within a known time.

These aims lead to different designs. A general-purpose system includes a graphical interface, many drivers and background services. Each is useful, but makes timing harder to predict. A real-time system leaves out unnecessary features and gives critical tasks priority. This makes it smaller and easier to test, but less flexible.

Using a general-purpose system for braking would be cheaper and familiar to developers, but a background process could cause a dangerous delay. Using a real-time system on an office computer would offer guarantees that are rarely needed and could limit the software available.

The choice should depend on the cost of missing a deadline. Where lives are at risk, predictability must come before features. For everyday computing, flexibility is more valuable.

**Key points:** average vs guaranteed performance, deterministic timing, fault recovery, features vs predictability, example of each, judgement by consequence.

## What happens when a computer boots

At power-on, the CPU needs instructions immediately, but RAM is volatile and contains nothing useful. The first program is therefore stored in non-volatile memory. This is the BIOS.

The BIOS prepares the hardware and runs a power-on self-test to check that memory works. It then looks for a storage device containing a boot sector. This holds a short program that understands the disk's file system and can find the operating system files. It loads the kernel into RAM, and the kernel then starts the drivers and services needed for the user to log in.

Splitting the process into stages gives flexibility. The BIOS does not need to understand every file system, so a disk can use a format created after the computer was made. Loading only the kernel first also avoids filling memory with parts that may not be needed.

The weakness is that each stage depends on the one before it. A damaged boot sector can stop the computer from starting even if all the user's files are intact. The stages also run before the operating system's protection is active, so harmful changes to them are serious.

**Key points:** need for non-volatile code, correct order, job of each stage, reason for the boot sector, benefit and weakness of the staged design.
