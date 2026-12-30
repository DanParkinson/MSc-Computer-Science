# Week 4 - Operating System Concepts

**Other files:** [Key takeaways](key_takeaways.md) · [Equations](equations.md) · [Example answers](example_answers.md) · [Quiz](quiz.md) · [Practice exam](../practice_exam.md)

## Contents

- **[Task scheduling](#task-scheduling)**: [Round-robin scheduling](#round-robin-scheduling) · [Context switch](#context-switch) · [Choosing the time slice](#choosing-the-time-slice) · [Pre-emptive scheduling](#pre-emptive-scheduling) · [Yielding](#yielding) · [Scheduling queues](#scheduling-queues) · [Interrupts and polling in scheduling](#interrupts-and-polling-in-scheduling) · [Task priority](#task-priority)
- **[Processes, threads and multitasking](#processes-threads-and-multitasking)**: [Process vs thread](#process-vs-thread) · [Process ID and process control block](#process-id-and-process-control-block) · [User-level and kernel-level threads](#user-level-and-kernel-level-threads) · [POSIX threads](#posix-threads) · [Joinable and detached threads](#joinable-and-detached-threads)
- **[Process parallelism](#process-parallelism)**: [Why designers moved to multicore](#why-designers-moved-to-multicore) · [Multiprocessor and multicore systems](#multiprocessor-and-multicore-systems) · [Shared memory problems](#shared-memory-problems) · [SMT and Hyperthreading](#smt-and-hyperthreading) · [Do they reduce switching overhead?](#do-they-reduce-switching-overhead) · [Limits on performance](#limits-on-performance)
- **[Thread safety](#thread-safety)**: [Race conditions](#race-conditions) · [Causes of thread-unsafe functions](#causes-of-thread-unsafe-functions) · [Reentrancy](#reentrancy) · [Library functions in threaded programs](#library-functions-in-threaded-programs)
- **[Operating system](#operating-system)**: [Layers](#operating-system-layers) · [Bare-metal systems](#bare-metal-systems)
- **[Kernel](#kernel)**: [User and kernel mode](#user-mode-and-kernel-mode)
- **[Abstraction](#abstraction)**: [Device drivers](#device-drivers)
- **[System calls](#system-calls)**
- **[Exceptions](#exceptions)**: [Four classes](#four-classes-of-exception) · [How they are handled](#how-an-exception-is-handled) · [Linux examples](#linux-examples) · [Exceptional control flow](#exceptional-control-flow)
- **[Types of operating system](#types-of-operating-system)**: [Real-time](#real-time-operating-systems) · [Command line vs graphical](#command-line-vs-graphical)
- **[Boot process](#boot-process)**

## Task scheduling

**Task scheduling** decides which task runs next on the CPU, and for how long. The part of the kernel that does this is the **scheduler**. Its policy is called a **scheduling algorithm**.

**Aim:** give every task a suitable share of CPU time while keeping the CPU busy with useful work.

| Approach | How it works | Main weakness |
| --- | --- | --- |
| **Job scheduling** (serial) | Finishes one whole program before starting the next | Others wait a long time |
| **Multitasking** | Runs a small part of each program in turn | Switching takes time, and every program needs memory at once |

Multitasking can still finish more work overall, because other tasks run while one waits for a disk.

### Round-robin scheduling

**Round-robin** gives each task in the queue a fixed **time slice**, then moves to the next. After the last task, it starts again.

```text
        +--------------- back of the queue ---------------+
        |                                                 |
        v                                                 |
  [ D ][ C ][ B ][ A ] --> CPU runs A for one time slice --+
   Ready queue (FIFO)          (finished tasks leave)
```

| Strength | Limitation | Way to reduce it |
| --- | --- | --- |
| Simple | Every switch costs time | Suitable time slice, fewer needless switches |
| Equal time for all | Urgent tasks wait behind unimportant ones | [Priority](#task-priority) |
| Predictable waiting time | Idle or waiting tasks waste their slice | [Yielding](#yielding), [I/O wait queue](#scheduling-queues) |

**Equal is not always fair.** A busy task needs more CPU time than one waiting for a disk.

For cycle time, CPU share and utilisation, see [Equations](equations.md#round-robin-scheduling).

### Context switch

A **context switch** pauses one task and resumes another.

1. Save the current task's CPU state, such as its registers, in its [process control block](#process-id-and-process-control-block).
2. Choose the next task.
3. Load that task's saved state.
4. Continue it from where it stopped.

No useful program work is done during the switch. This lost time is the **task-switching overhead**.

### Choosing the time slice

| | Short slice | Long slice |
| --- | --- | --- |
| Responsiveness | Better, as tasks run more often | Worse, as tasks wait longer |
| Switching overhead | High | Low |
| Useful CPU utilisation | Lower | Higher |
| Suits | Interactive work | Long calculations |

**Analogy:** reading five books one paragraph at a time means spending most of your time swapping books.

### Pre-emptive scheduling

| | Pre-emptive | Non-pre-emptive |
| --- | --- | --- |
| Who ends the turn | The scheduler, using a timer | The task itself |
| Badly behaved task | Is stopped at the end of its slice | Can hold the CPU |
| Responsiveness | Good | Depends on every task cooperating |
| Cost | More context switches | Fewer switches |

A **Repetitive Interrupt Timer (RIT)** interrupts the CPU at regular intervals, so the scheduler regains control.

**Example:** Windows calls the time slice a **quantum**. If a higher-priority thread becomes ready, the running thread can be stopped before its quantum ends.

**When Windows chooses a new thread:**

- A thread becomes ready.
- The running thread finishes, waits, yields or uses up its quantum.
- A thread's priority changes.
- A thread is no longer allowed to run on its current processor.

### Yielding

A task **yields** when it gives up the rest of its time slice, usually because it has nothing to do.

| Effect | Why |
| --- | --- |
| **Cycle gets shorter** | Unused time is skipped |
| **Active tasks run more often** | Their turn comes round sooner |
| **Active tasks get a larger CPU share** | Same slice in a shorter cycle |
| **Overhead takes a larger share** | A yielding task still costs a switch but does no useful work |
| **Timing is less predictable** | Slice lengths now vary. This variation is called **jitter** |

**Compare with the right case.** Yielding is much better than letting idle tasks waste their whole slice. It is still less efficient than not scheduling them at all.

With yielding, the longest wait is still known, but the average is not. This matters in real-time systems.

### Scheduling queues

Using more than one queue avoids resuming tasks that cannot do any work.

```text
              time slice ends
        +------------------------+
        v                        |
   Ready queue ------------->  Running ------> Finished
        ^                        |
        | interrupt:             | asks for I/O
        | I/O complete           v
        +------------------ I/O wait queue
```

- **Ready queue:** tasks that can run now.
- **I/O wait queue:** tasks waiting for a device, such as a disk.

**Benefit:** waiting tasks use no time slices and cause no repeated switches.

**Trade-off:** the scheduler is more complex. A task whose I/O has finished may still wait its turn in the ready queue.

### Interrupts and polling in scheduling

The scheduler needs to know when a waiting task's I/O has finished.

| | Polling | Interrupts |
| --- | --- | --- |
| Method | The task wakes repeatedly to check the device | The device signals when it is done |
| CPU use while waiting | Wasteful for slow devices | None |
| Response | Delayed until the next check | Usually fast |
| Timing | Checks happen at known times | Can arrive at any moment |
| Best for | Frequent events, or simple systems with fixed timing | Rare or unpredictable events |

**In a real-time system:** interrupts give a quick response to urgent events, but bursts can delay other work. Polling has a predictable cost, but an event may wait for the next check.

For how each one works, see [Week 3](../week_3_building_a_system/content.md#polling-vs-interrupts).

### Task priority

**Priority** means giving important tasks more CPU time, or running them more often.

| Method | How it works | Trade-off |
| --- | --- | --- |
| **Different slice lengths** | Important tasks get longer slices | Hard to manage in practice |
| **Queue position** | Important tasks go ahead of others | Low-priority tasks wait longer |
| **Several queues** | Separate high, medium and low queues | More complex. Low queues may be neglected |
| **Earliest Deadline First (EDF)** | The task with the nearest deadline runs first | Needs known deadlines. Common in real-time systems |

- **Linux:** -20 is the highest priority, 0 the default and +19 the lowest. **Lower numbers mean higher priority.**
- **Windows:** higher numbers mean higher priority. The first ready thread at the highest level runs.
- **Example:** a server gives live customer orders high priority and a daily stock report low priority.

**Main risk: starvation.** A low-priority task may never run if important tasks are always ready. Slowly raising the priority of waiting tasks, called **ageing**, prevents this.

## Processes, threads and multitasking

| Term | Meaning |
| --- | --- |
| **Process** | A running program with its own private memory |
| **Thread** | A separate path of execution inside a process |
| **Task** | A general term for a process or thread |
| **Daemon** | A background process that provides a service |

### Process vs thread

| | Process | Thread |
| --- | --- | --- |
| Memory | Private | Shared with other threads in the process |
| Sharing data | Harder, needs the OS | Easy |
| Protection | One crash should not affect other processes | One thread can damage another's data |
| Has its own | Memory, files and at least one thread | Thread ID, stack, program counter and registers |
| Switching cost | Higher | Lower, as there is less state to change |
| Exists | Independently | Only inside a process |
| Best for | Separate programs | Parts of one program that work together |

**Example:** a recording app uses one thread to read the microphone and another to write to disk, so the recording is not interrupted.

**Key trade-off:** shared memory makes threads efficient, but creates [thread safety](#thread-safety) problems.

### Process ID and process control block

- **Process ID (PID):** a unique number given to each process when it starts.
- **Process control block (PCB):** the operating system's record of that process.

**A PCB holds:**

- process state, such as starting, ready or waiting
- parent process
- priority and privileges
- I/O information
- saved CPU state while the process is paused

The scheduler uses this to choose tasks and to resume them correctly.

### User-level and kernel-level threads

| | User-level threads | Kernel-level threads |
| --- | --- | --- |
| Managed by | The program | The operating system |
| Can the kernel see them? | No, only the process | Yes |
| Scheduling policy | Custom for each program | The same for all programs |
| Strength | Flexible | Consistent and fair, with less work for the programmer |
| Weakness | The OS cannot balance them | Must accept the OS's rules |

Most systems prefer **kernel-level threads**. Programs ask for them through an **API** (Application Programming Interface), a set of routines supplied by the OS.

### POSIX threads

**POSIX threads (Pthreads)** is a standard way for C programs to create and control threads. It is available on all Linux systems.

| Function | What it does |
| --- | --- |
| `pthread_create` | Starts a new thread |
| `pthread_self` | Returns the thread's own ID |
| `pthread_exit` | Ends the current thread |
| `pthread_cancel` | Ends another thread |
| `pthread_join` | Waits for a thread to finish, then frees its memory (**reaping**) |
| `pthread_detach` | Makes a thread free its own memory when it ends |
| `pthread_once` | Runs set-up code only once, however many threads call it |

**Main and peer threads:** every process starts with one **main thread**. Threads created later are its **peers**, not its children. Any thread can create, wait for or end another.

**Danger:** calling `exit` from any thread ends the whole process.

### Joinable and detached threads

| | Joinable (default) | Detached |
| --- | --- | --- |
| Memory freed | When another thread joins it | Automatically when it ends |
| Can others wait for it? | Yes | No |
| Can return a result? | Yes | Not through a join |
| Main risk | **Memory leak** if never joined | No built-in way to know when it has finished |
| Best for | Splitting a calculation, then combining results | Independent work, such as web requests |

**Rule:** every thread should be either joined or detached.

## Process parallelism

**Process parallelism** means running several processes at the same time on different CPUs or cores.

**Apparent parallelism** is different: one core switches between tasks so quickly that they seem to run together.

| Approach | How it works | True parallelism? | Main limitation |
| --- | --- | --- | --- |
| **Uniprocessor multithreading** | One CPU gives each thread a short turn | No | Only one CPU's worth of work |
| **Multiprocessor** | Several separate CPUs | Yes | Cost, and sharing data between CPUs |
| **Multicore** | Several CPU cores on one chip | Yes | Cores share memory, buses and I/O |
| **SMT / Hyperthreading** | One core works on several threads at once | Partly | Threads compete for one core's hardware |

These can be combined. A chip with 8 cores and 2 threads per core can hold 16 running threads.

### Why designers moved to multicore

[Superscalar](../week_1_discovering_computer_architecture/content.md#superscalar) processors start several instructions at once from **one** thread. This is **instruction-level parallelism (ILP)**.

- **The limit:** many instructions depend on earlier ones. Programs often average only 2-3 instructions per cycle.
- **The cost:** extra ILP hardware might add 1% performance for 20% more power.
- **The alternative:** use the transistors for more cores. This is **thread-level parallelism (TLP)**.

### Multiprocessor and multicore systems

**How work is shared:** each process can have its own CPU, which switches between that process's threads. Each core can also have its own scheduling queue.

| | One processor | Several processors or cores |
| --- | --- | --- |
| Performance | Tasks share one CPU | Tasks run at the same time |
| Sharing data | Simple, as one CPU accesses memory | Harder, as CPUs compete and may hold old copies |
| Scheduling | One queue | Must also choose **where** each task runs |
| Protecting OS data | Simpler | Needs locks, as the kernel may run on several cores at once |
| Best for | Small, low-cost systems | Servers and heavy parallel work |

A computer may have hundreds of processes, so a core for each would be too expensive. Most are idle much of the time, so tasks still share cores.

### Shared memory problems

In a **shared memory architecture**, all CPUs can access the same memory.

| Problem | What happens | Ways to reduce it | Trade-off |
| --- | --- | --- | --- |
| **Congestion** | Many cores want memory at once | A cache for each core, plus a larger shared cache | More chip area |
| **Incoherent data** | One core uses an old copy of a value | [Cache coherency](../week_2_making_memories/content.md#cache-coherency) hardware | Extra traffic between cores |
| **Race conditions** | Two threads change the same data | [Locks](#race-conditions) | Threads wait for each other |

### SMT and Hyperthreading

**Simultaneous multithreading (SMT)** lets one core work on several threads at once. **Hyperthreading** is Intel's name for it.

The core has a separate set of **state** for each thread, such as registers. The threads share the calculation units and cache.

```text
Without SMT:  [ A works ][ A stalled... wasted ][ switch ][ B works ]
With SMT:     [ A works ][ A stalled           ][ A works ]
              [ B uses the parts that A leaves free       ]
```

- **Why it helps:** when one thread waits for memory, another uses the core. No full context switch is needed.
- **Why the gain is limited:** threads compete for the same hardware. Four threads might give twice the performance, not four times.
- **When it helps least:** when one thread already keeps the core busy.

**It is not always worth it.** Intel removed Hyperthreading from some 2024 processors, aiming to do more work per watt. Tests of AMD chips still showed benefits, so the right choice depends on the design and workload.

### Do they reduce switching overhead?

- **SMT does.** The state of several threads is already in the core, so moving between them is very cheap.
- **Multicore does not make each switch cheaper.** It spreads tasks across cores, so each core has fewer to switch between.
- **Neither removes it.** With more ready threads than hardware can hold, normal context switches still happen.

### Limits on performance

Doubling the cores or threads does not double performance, because:

- some of the program must run in order ([Amdahl's Law](../week_1_discovering_computer_architecture/content.md#amdahls-law))
- cores share memory, buses and I/O
- threads must wait for locks
- the operating system adds overhead

For worked figures, see [Equations](equations.md#performance-from-more-cores-and-threads).

## Thread safety

A function is **thread-safe** if it always gives correct results when several threads call it at the same time.

### Race conditions

A **race condition** happens when the result depends on which thread gets there first.

**Example:** two threads each add 1 to a shared counter that holds 5.

```text
Thread A reads 5
                    Thread B reads 5
Thread A writes 6
                    Thread B writes 6     <-- should be 7
```

Races are hard to find, because the program may work correctly most of the time.

**Main fix:** a **mutex** (mutual exclusion lock) lets only one thread use the shared data at a time.

**Trade-off:** locks slow the program, because threads must wait for each other.

### Causes of thread-unsafe functions

| Class | Problem | Fix | Drawback |
| --- | --- | --- | --- |
| **1** | Shared variables are not protected | Add a lock | Slower |
| **2** | Remembers a value between calls, such as `rand` | Rewrite so the caller supplies the value | Every call must change |
| **3** | Returns a pointer to shared static data, such as `ctime` | Rewrite it, or use **lock-and-copy** | Slower, extra copying |
| **4** | Calls another unsafe function | Depends on the class of that function | A lock is not enough for class 2 |

**Lock-and-copy:** lock, call the function, copy its result to private memory, then unlock.

### Reentrancy

A **reentrant** function uses **no shared data** when several threads call it. It needs no locks.

```text
+-------------- All functions --------------+
|  +------ Thread-safe ------+              |
|  |   +-- Reentrant --+     |  Thread-     |
|  |   |  no shared    |     |  unsafe      |
|  |   |  data         |     |              |
|  |   +---------------+     |              |
|  +-------------------------+              |
+-------------------------------------------+
```

| | Thread-safe with locks | Reentrant |
| --- | --- | --- |
| Shared data | Used, but protected | None |
| Speed | Slower, due to locking | Usually faster |
| Caller | Often needs no changes | May have to supply its own storage |

**Every reentrant function is thread-safe, but not every thread-safe function is reentrant.**

- **Explicitly reentrant:** uses only its own local data, so it is always safe.
- **Implicitly reentrant:** takes pointers, so it is safe only if each thread passes its own data.

### Library functions in threaded programs

Most standard C library functions on Linux are thread-safe, including `malloc` and `printf`. A few are not.

| Unsafe function | Class | Reentrant version |
| --- | --- | --- |
| `rand` | 2 | `rand_r` |
| `strtok` | 2 | `strtok_r` |
| `ctime` | 3 | `ctime_r` |
| `localtime` | 3 | `localtime_r` |

**How to reduce the risk:**

1. Check the documentation.
2. Use the reentrant version, usually ending in `_r`.
3. If there is none, use lock-and-copy. This does not work for class 2 functions.

## Operating system

An **operating system (OS)** is a collection of software, working at different levels, that hides the true hardware from programs and users. It also shares the computer's resources between them.

### Operating system layers

```text
+--------------------------------------------------+
|  User applications      |  OS utilities          |   user mode
+--------------------------------------------------+
|  Operating system kernel                         |   kernel mode
|  Device drivers (OS and third-party)             |
+--------------------------------------------------+
|  BIOS and boot code (mainly used at start-up)    |
+--------------------------------------------------+
|  Hardware                                        |
+--------------------------------------------------+
```

| Layer | Job |
| --- | --- |
| **User applications** | Do what the user wants. They reach hardware through the kernel |
| **OS utilities** | Supplied tools, such as file management and settings |
| **Kernel** | The core of the OS. Controls hardware, memory, CPU time and access |
| **Device drivers** | Translate general requests into commands for one device |
| **Boot code** | Short program on the disk that starts loading the OS |
| **BIOS** | First code to run at power-on |
| **Hardware** | CPU, memory, disks and other devices |

### Bare-metal systems

A **bare-metal** system runs its program directly on the hardware, with no operating system.

| | Bare metal | With an operating system |
| --- | --- | --- |
| Hardware access | Direct | Through the kernel and drivers |
| Overhead | Very low | Uses CPU time and memory |
| Timing | Easier to predict | Depends on the scheduler and other programs |
| Portability | Tied to one design | Programs run on different hardware |
| Multiple programs | The programmer must build this | Built in |
| Protection | One fault can stop everything | Faults can be contained |
| Best for | Small, single-purpose devices | Computers that run many programs |

It still needs its program in non-volatile memory. Otherwise the CPU would read random values from RAM at power-on and crash.

## Kernel

The **kernel** is the central part of the operating system. It stays in memory while the computer runs.

| Job | Why it is needed |
| --- | --- |
| **Controls hardware access** | One reliable, secure method instead of each program using its own |
| **Manages memory** | Gives each program memory and stops it using another's |
| **Shares CPU time** | Lets many programs run fairly |
| **Handles faults** | Stops one failing program from harming others |
| **Controls permissions** | Different users have different rights, which also apply to their programs |
| **Manages I/O devices** | Services interrupts and handles devices being added or removed |

**Limitation:** the kernel has full access to the machine, so a fault in it can crash the whole system. Kernel work also uses time that programs could have used.

### User mode and kernel mode

| | User mode | Kernel mode |
| --- | --- | --- |
| Runs | Applications | Kernel and exception handlers |
| Can do | Limited instructions, its own memory | Everything, including **privileged instructions** |
| Enter by | Normal program execution | System call, interrupt or other exception |

**Why have two modes:** a faulty or harmful program cannot directly control hardware or change another program's memory.

**Trade-off:** switching between modes takes time, so making many small requests to the kernel is slow.

## Abstraction

**Abstraction** hides different hardware behind one simple, consistent interface.

**Example:** a program asks the kernel to read a file. It does not matter whether the file is on a hard disk, SSD or USB stick, because the driver deals with the differences.

```text
Application  -->  Kernel  -->  Device driver  -->  Device
"read file"       checks        sends the          HDD, SSD or USB
                  request       right commands
```

| Who | How abstraction helps |
| --- | --- |
| **Programmers** | Write one version for many computers |
| **Users** | Applications work in a familiar way on different hardware |
| **Hardware makers** | Can add a new device by supplying a driver |

**Limitations:**

- Extra layers add some delay.
- Special device features may be hidden or need specialist software.
- It relies on correct drivers. A poor one can make the system unstable.

**When direct control is better:** small embedded systems, or tasks with very strict timing.

### Device drivers

A **device driver** is software that lets the operating system control a particular device.

- **Built-in drivers** cover common devices.
- **Third-party drivers** come from the device maker, and are often needed for new or unusual hardware. Common ones may later be included with the OS.

## System calls

A **system call** is a program's request for a service from the kernel, such as reading a file or starting another program.

```text
User mode                          Kernel mode
1. Program puts the call number
   and arguments in registers
2. Runs the syscall instruction -->  3. Kernel finds and runs the right routine
5. Next instruction runs       <--   4. Result is returned
```

| | Normal function call | System call |
| --- | --- | --- |
| Runs in | User mode | Kernel mode |
| Stack used | The program's own | The kernel's |
| Can use privileged instructions | No | Yes |
| Speed | Fast | Slower, because of the switch to the kernel and back |

**Why they are safe:** a program can enter the kernel only through fixed entry points. The kernel can check the request and permissions before acting.

**Common Linux calls:**

| Purpose | Calls |
| --- | --- |
| Files | `open`, `read`, `write`, `close` |
| Processes | `fork` (create a process), `execve` (run a program), `_exit` (end) |
| Signals | `kill` (send a signal to a process) |

Programs normally use **wrapper functions** from a library, which prepare and make the system call for them.

**Reducing the cost:** group small requests together, for example by reading a large block once instead of one byte at a time.

## Exceptions

An **exception** is a sudden change in the normal order of execution, caused by an event that the processor detects. Control passes to an **exception handler** in the operating system.

### Four classes of exception

| Class | Cause | Timing | Afterwards | Example |
| --- | --- | --- | --- | --- |
| **Interrupt** | Signal from an I/O device | Asynchronous | Continues with the **next** instruction | Disk transfer finished, timer |
| **Trap** | Deliberate request by the program | Synchronous | Continues with the **next** instruction | System call |
| **Fault** | Error that may be fixable | Synchronous | **Repeats** the same instruction, or ends the program | Page fault |
| **Abort** | Fatal error that cannot be fixed | Synchronous | **Never** returns to the program | Memory hardware error |

- **Asynchronous:** not caused by the instruction that is running.
- **Synchronous:** caused directly by the current instruction.

**Why a fault repeats the instruction:** in a [page fault](../week_5_memory_management_and_file_systems/content.md#page-faults), the data needed is on disk rather than in memory. The handler loads it, then the same instruction runs again and succeeds.

### How an exception is handled

1. The processor detects an event and finds its **exception number**.
2. It saves the return address and other state on the **kernel's stack**.
3. It uses the number to look up the handler's address in the **exception table**.
4. The handler runs in **kernel mode**.
5. The saved state is restored and the program continues, or the program is ended.

The operating system sets up the exception table when the computer boots.

**Hardware and software share the work:** hardware detects the event and starts the handler. Software in the handler decides what to do.

### Linux examples

These apply to x86-64 processors:

| Number | Exception | Class | Result |
| --- | --- | --- | --- |
| 0 | Divide error | Fault | Program ends |
| 13 | General protection fault | Fault | Program ends. Often shown as "Segmentation fault" |
| 14 | Page fault | Fault | Page is loaded and the instruction repeats |
| 18 | Machine check | Abort | Program ends |
| 32-255 | Defined by the OS | Interrupt or trap | Depends on the event |

Divide errors are classed as faults, but Linux chooses not to recover from them.

### Operating system vs language exceptions

| | OS-level exceptions | Language exceptions (Java, C++) |
| --- | --- | --- |
| Handled by | Hardware and the kernel | The program, using `try` and `catch` |
| Mode | Kernel mode | User mode |
| Causes | Devices, system calls, hardware or memory errors | Program conditions, such as invalid input |
| Affects | The whole system may be involved | Only that program |

**Why the difference matters:** a program can handle its own expected errors, but only the kernel can safely deal with hardware and protect other programs.

### Exceptional control flow

**Exceptional control flow (ECF)** is the general name for sudden changes in execution at any level.

| Level | Example |
| --- | --- |
| **Hardware** | An event triggers an exception handler |
| **Operating system** | The kernel switches from one process to another (a **context switch**) |
| **Application** | One process sends a signal that runs another's **signal handler** |

**Why it matters:** ECF makes I/O, system calls, virtual memory and multitasking possible. Without it, the CPU could not respond to events outside the running program.

## Types of operating system

No single operating system suits every need. They differ because of their purpose, history and developers.

| Type | Priorities | Examples |
| --- | --- | --- |
| **General-purpose** | Many uses, good average performance, wide hardware support | Windows, macOS, Linux |
| **Mobile** | Battery life, small size, touch, mobile networks | Android, iOS |
| **Real-time (RTOS)** | Predictable timing, safety, fast recovery | QNX, RTLinux, OSE |

| Design choice | General-purpose OS | Embedded or real-time OS |
| --- | --- | --- |
| Features | Many | Only those needed |
| Main goal | Good average performance and fairness | Meeting every deadline |
| Hardware | Many possible devices | Known in advance |
| Size | Large | Small |
| User interface | Usually graphical | Often little or none |

**Open source** systems can be inspected and changed by anyone. **Proprietary** systems are controlled by their owner. Having many systems gives choice, but makes software and file compatibility harder.

### Real-time operating systems

A **real-time operating system** must finish certain work **within a known time**. This predictability is called being **deterministic**.

- **Example:** emergency braking must not be delayed by another process.
- **Recovery:** after a fault, it must return to a safe state within a fixed time.
- **Trade-off:** it gives up features and sometimes average speed to gain certainty.

**Real-time does not mean fastest.** It means predictable.

### Command line vs graphical

| | Command line | Graphical |
| --- | --- | --- |
| Interaction | Typed commands, read by a **shell** | Windows, icons, touch or pointer |
| Strengths | Precise, easy to repeat with **scripts**, uses few resources | Easy to learn |
| Weaknesses | Commands must be learned | Slow for repeated work, uses more resources |
| Best for | Administration, servers, automation | Everyday use |
| Examples | MS-DOS, Unix | Windows, macOS, Android |

Many graphical systems also provide a command line, so users can have both.

**Script example:** delete all image files older than seven days, once a week.

## Boot process

**Booting** takes a computer from power-on to a running operating system.

```text
Power on --> BIOS --> Boot sector code --> Kernel --> Login
```

1. **Power on:** the CPU starts reading instructions from a fixed address. RAM is empty, so this code must be in non-volatile memory.
2. **BIOS** (Basic Input Output System): prepares the hardware, runs a **power-on self-test** on memory, and looks for a disk to start from.
3. **Boot sector:** a short program at a known place on the disk. It knows how to read that disk's file system and find the OS files.
4. **Kernel:** loaded into RAM. It then starts drivers and services.
5. **Login:** the user can start work.

**Why the BIOS does not do everything:** disks can use many file systems, and new ones appear after a computer is made. The boot sector goes with the disk, so the BIOS only needs to know where to find it.

**Why only the kernel loads first:** the rest may not be needed, so it can be loaded later. This saves memory and time.
