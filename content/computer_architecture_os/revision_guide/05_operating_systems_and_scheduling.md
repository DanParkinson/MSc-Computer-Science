# 5. Operating Systems and Scheduling

## What an operating system does

- Sits between hardware and software, shares resources and hides hardware differences (**abstraction**).
- **Kernel:** the core. It manages CPU time, memory, devices and permissions.
- **User mode** has limited rights. **Kernel mode** has full access.
- **System call:** how a program asks the kernel for a service.
- **Bare metal** has no OS. It is fast and predictable, but has no built-in protection or multitasking.
- **Boot order:** BIOS → boot sector → kernel → login.

**Detail:** [Operating system](../week_4_operating_system_concepts/content.md#operating-system) · [Kernel](../week_4_operating_system_concepts/content.md#kernel)

## Exceptions

| Class | Cause | What happens next |
| --- | --- | --- |
| **Interrupt** | External device | Next instruction |
| **Trap** | Deliberate, such as a system call | Next instruction |
| **Fault** | Error that may be fixable, such as a page fault | Same instruction again, or program ends |
| **Abort** | Fatal hardware error | Never returns |

Only interrupts are **asynchronous**. The others are caused by the current instruction.

**Detail:** [Exceptions](../week_4_operating_system_concepts/content.md#exceptions)

## Round-robin scheduling

- Each task gets a **time slice** in turn. A timer stops tasks that run too long.
- **Context switch:** save one task's state and load another's. This is overhead.

| Time slice | Gain | Cost |
| --- | --- | --- |
| Short | Responsive | More time lost to switching |
| Long | Efficient | Tasks wait longer |

**When tasks yield:**

- The cycle gets shorter, and each active task gets a **larger share**.
- Overall useful utilisation **falls**, because yielding tasks still cost a switch.
- It is still much better than wasting whole slices.
- **Best fix:** move waiting tasks to an **I/O wait queue**, so they are not switched to at all.

**Priority** lets urgent work run first, but low-priority tasks may never run (**starvation**).

**Detail:** [Task scheduling](../week_4_operating_system_concepts/content.md#task-scheduling) · [Calculations](../week_4_operating_system_concepts/equations.md#round-robin-scheduling) · [Model essay](../week_4_operating_system_concepts/example_answers.md#round-robin-scheduling-essay-practice-exam)

## Processes and threads

| | Process | Thread |
| --- | --- | --- |
| Memory | Private | Shared within the process |
| Switching | Slower | Faster |
| Protection | Strong | Weak |

- **PCB:** stores a process's state, priority and saved CPU data.
- **Race condition:** the result depends on which thread gets there first.
- **Mutex:** lets one thread in at a time. It is safe, but adds waiting.
- **Reentrant** functions use no shared data, so they need no lock.
- **Join** or **detach** every thread to avoid memory leaks.

**Detail:** [Process vs thread](../week_4_operating_system_concepts/content.md#process-vs-thread) · [Thread safety](../week_4_operating_system_concepts/content.md#thread-safety)

## Running threads in parallel

- **One core:** switches quickly, so work only appears parallel.
- **Multicore:** true parallel work, but cores share memory.
- **SMT (Hyperthreading):** one core works on several threads. Uses idle hardware, but threads compete for it.
- **Twice the cores does not mean twice the speed.**

**Detail:** [Process parallelism](../week_4_operating_system_concepts/content.md#process-parallelism)
