# Week 4 - Equations

## Contents

- [Round-robin scheduling](#round-robin-scheduling)
- [Worked example: all tasks active](#worked-example-all-tasks-active)
- [Worked example: half the tasks yield](#worked-example-half-the-tasks-yield)
- [Effect of the time slice](#effect-of-the-time-slice)
- [Removing waiting tasks from the queue](#removing-waiting-tasks-from-the-queue)
- [Effect of switching more often](#effect-of-switching-more-often)
- [Performance from more cores and threads](#performance-from-more-cores-and-threads)

## Round-robin scheduling

**Use when:** tasks take turns on one CPU core, with a fixed time slice and switching time.

| Symbol | Meaning | Unit |
| --- | --- | --- |
| $N_a$ | Active tasks, which use their full slice | tasks |
| $N_y$ | Tasks that yield immediately | tasks |
| $t_s$ | Useful time slice per active task | ms |
| $t_c$ | Context switch time | ms |
| $T$ | Time for one full cycle | ms |

**Cycle time**

$$T = N_a(t_s + t_c) + N_y t_c$$

**CPU share of one active task**

$$\text{Share} = \frac{t_s}{T} \times 100\%$$

**Repeat frequency** (convert $T$ to seconds first)

$$f = \frac{1}{T}$$

**Overall useful utilisation**

$$U = \frac{N_a t_s}{T} \times 100\%$$

**Switching overhead**

$$\text{Overhead} = \frac{(N_a + N_y)t_c}{T} \times 100\%$$

**Check:** utilisation + overhead = 100%.

**Watch the wording.** "20 ms slice plus 5 ms switch" means 25 ms per turn. If the question says 25 ms *in total*, the switch is already included.

## Worked example: all tasks active

100 tasks each get a 20 ms slice. Each switch takes 5 ms.

1. **Time per task:** 20 + 5 = 25 ms
2. **Cycle time:** 100 × 25 = 2500 ms = 2.5 s
3. **Share per task:** 20 / 2500 = 0.008 = **0.8%**
4. **Frequency:** 1 / 2.5 = **0.4 Hz**
5. **Useful utilisation:** (100 × 20) / 2500 = **80%**
6. **Overhead:** (100 × 5) / 2500 = **20%**

## Worked example: half the tasks yield

Now 50 of the 100 tasks yield as soon as the switch finishes.

1. **Active tasks:** 50 × 25 = 1250 ms
2. **Yielding tasks:** 50 × 5 = 250 ms
3. **Cycle time:** 1250 + 250 = 1500 ms = 1.5 s
4. **Share per active task:** 20 / 1500 = **1.33%**
5. **Frequency:** 1 / 1.5 = **0.67 Hz**
6. **Useful utilisation:** (50 × 20) / 1500 = **66.7%**
7. **Overhead:** (100 × 5) / 1500 = **33.3%**

**What it shows:** each active task gets more CPU time and runs more often, but overall useful utilisation falls. All 100 switches still happen, and only 50 lead to useful work.

The textbook gives 0.66 Hz. Correctly rounded, it is 0.67 Hz.

## Effect of the time slice

100 active tasks, with a 5 ms switch:

| Time slice | Cycle time | Useful utilisation |
| --- | --- | --- |
| 5 ms | 100 × 10 = 1000 ms | 5 / 10 = 50% |
| 20 ms | 100 × 25 = 2500 ms | 20 / 25 = 80% |
| 95 ms | 100 × 100 = 10,000 ms | 95 / 100 = 95% |

A longer slice wastes less time, but each task waits longer for its next turn.

When every task is active, the number of tasks cancels out:

$$U = \frac{t_s}{t_s + t_c}$$

## Removing waiting tasks from the queue

Using the yielding example, move the 50 idle tasks to a wait queue. They no longer cause any switches.

1. **Cycle time:** 50 × 25 = 1250 ms = 1.25 s
2. **Share per active task:** 20 / 1250 = **1.6%**
3. **Frequency:** 1 / 1.25 = **0.8 Hz**
4. **Useful utilisation:** (50 × 20) / 1250 = **80%**

| | All 100 active | 50 yield | 50 in a wait queue |
| --- | --- | --- | --- |
| Cycle time | 2500 ms | 1500 ms | 1250 ms |
| Share per active task | 0.8% | 1.33% | 1.6% |
| Useful utilisation | 80% | 66.7% | 80% |

For a similar question with different numbers, see the [practice exam answer](example_answers.md#round-robin-scheduling-essay-practice-exam).

## Effect of switching more often

**Example:** the time slice changes from 10 ms to 1 ms. Assume that each switch takes 0.1 ms.

- **Before:** 10 / (10 + 0.1) = **99.0%** useful
- **After:** 1 / (1 + 0.1) = **90.9%** useful

Overhead rises from about 1% to 9%. Tasks respond sooner, but less useful work is done.

## Performance from more cores and threads

**Use when:** comparing a real gain in performance with the increase in hardware.

$$\text{Speedup} = \frac{\text{new score}}{\text{old score}}$$

$$\text{Scaling efficiency} = \frac{\text{speedup}}{\text{increase in cores}} \times 100\%$$

| Processor | Cores | Threads | Benchmark score |
| --- | --- | --- | --- |
| AMD 2920X | 12 | 24 | 1925 |
| AMD 2990WX | 32 | 64 | 4142 |
| Intel i7-9700KF | 8 | 8 | 1062 |
| Intel i9-9980XE | 18 | 36 | 2851 |

**AMD comparison:**

1. Increase in cores: 32 / 12 = 2.67 times
2. Speedup: 4142 / 1925 = 2.15 times
3. Scaling efficiency: 2.15 / 2.67 = **about 81%**

**Intel comparison:**

1. Increase in cores: 18 / 8 = 2.25 times
2. Increase in threads: 36 / 8 = 4.5 times
3. Speedup: 2851 / 1062 = **2.68 times**

**What it shows:** the Intel gain is more than the increase in cores but much less than the increase in threads. This fits the idea that SMT helps, but less than full cores do.

**Limitation:** this is one benchmark, and the chips also differ in other ways. Choose a benchmark that matches the real workload.

**Upper limit:** 8 cores with 4 threads each can hold 8 × 4 = 32 threads. The textbook suggests that a gain of about 8 times is realistic with the right workload, not 32.
