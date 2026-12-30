# Practice Exam

What the module's practice exam looked like, how to pick up marks, and checked answers to the calculations.

For a condensed summary by topic, see the [Revision guide](revision_guide/README.md).

## Style of the exam

- **Five long essay questions**, each split into parts (a) to (d).
- **Calculations come first**, then written parts asking you to analyse or evaluate the result.
- **Word counts are suggested**, usually 150-300 words for the written parts. The von Neumann essay was 450-550.
- **The question gives its own assumptions and units.** Use them, even if they differ from the notes.

| Question | Topic | Week |
| --- | --- | --- |
| 1 | Von Neumann architecture and bottleneck | [Week 1](week_1_discovering_computer_architecture/example_answers.md#von-neumann-essay-practice-exam) |
| 2 | Memory maps, alignment | [Week 2](week_2_making_memories/example_answers.md#memory-map-essay-practice-exam) |
| 3 | Cache hit rate and AMAT | [Week 2](week_2_making_memories/example_answers.md#cache-and-amat-essay-practice-exam) |
| 4 | Magnetic disk timing and transfer rate | [Week 3](week_3_building_a_system/example_answers.md#magnetic-disk-essay-practice-exam) |
| 5 | Round-robin scheduling | [Week 4](week_4_operating_system_concepts/example_answers.md#round-robin-scheduling-essay-practice-exam) |

## How to pick up marks

**Command words**

| Word | What to do |
| --- | --- |
| Explain | Say how it works and why |
| Critically analyse | Show cause and effect, and when it matters most |
| Critically evaluate | Give benefits and limits, then reach a judgement |
| Justify | Link the choice to this workload |
| Distinguish | State the difference directly |

**Written parts**

1. **Explain, do not list.** For each point: what it is, why it happens, and what effect it has.
2. **Tie it to the workload** in the question, and say when the problem becomes serious.
3. **Give a trade-off** for every solution.
4. **Link the parts.** Solutions in (d) should fix the problems in (c).
5. **Separate the limitation from the mitigation.** Caching reduces the bottleneck but does not remove it.
6. **Do not overclaim.** A 12% better memory access time does not make the whole system 12% faster.
7. **End with a judgement.**

**Calculations**

1. Write the formula, then the numbers, then the answer **with units**.
2. Check that you have answered every part. Look for "and" in the question.
3. For a percentage change, divide by the **original** value.
4. Do a quick check, such as making sure the parts add up to the total.

**Before you finish:** attempt every part. A labelled table or a formula with numbers can earn marks even if you run out of time.

## Questions and checked calculations

### 1. Von Neumann architecture

(a) Explain the stored-program principle and the roles of the processor, main memory and I/O. Assess one advantage. (b) Critically analyse the bottleneck, and distinguish the limitation from ways to mitigate it. (c) Choose a modern workload and examine two challenges. (d) Evaluate two architectural approaches, with at least one trade-off for each.

See the [model answer](week_1_discovering_computer_architecture/example_answers.md#von-neumann-essay-practice-exam).

### 2. Memory map

Map the first 128 KB of a 32-bit address space from 0x00000000, in the order ROM 32 KB, RAM 16 KB, Flash 16 KB, memory-mapped I/O 8 KB, then unused. (a) Give the inclusive address ranges. (b) Calculate allocated and unused capacity, and check for gaps. (c) Analyse why 32-bit I/O registers need 4-byte alignment. (d) Evaluate two design considerations when allocating the regions.

| Region | Start | End | Capacity |
| --- | --- | --- | --- |
| ROM | 0x00000000 | 0x00007FFF | 32 KB |
| RAM | 0x00008000 | 0x0000BFFF | 16 KB |
| Flash | 0x0000C000 | 0x0000FFFF | 16 KB |
| I/O | 0x00010000 | 0x00011FFF | 8 KB |
| UNUSED | 0x00012000 | 0x0001FFFF | 56 KB |

- **Allocated:** 32 + 16 + 16 + 8 = 72 KB = 73,728 bytes
- **Unused:** 128 - 72 = 56 KB = 57,344 bytes
- **Method:** end = start + size in bytes - 1. The next region starts at end + 1, so there are no gaps or overlaps.

See the [model answer](week_2_making_memories/example_answers.md#memory-map-essay-practice-exam).

### 3. Cache and AMAT

A cache has a 92% hit rate and a 2-cycle lookup. A miss then needs a 6-cycle DRAM read and a 2-cycle cache fill, with no overlap. (a) Find hit time, miss time and average memory access time (AMAT). (b) Repeat for a 96% hit rate and find the percentage reduction. (c) Analyse how hit rate affects performance. (d) Evaluate the benefits and limits of a larger cache.

- **Hit time:** 2 cycles
- **Miss time:** 2 + 6 + 2 = 10 cycles
- **AMAT at 92%:** (0.92 × 2) + (0.08 × 10) = 2.64 cycles
- **AMAT at 96%:** (0.96 × 2) + (0.04 × 10) = 2.32 cycles
- **Reduction:** (2.64 - 2.32) / 2.64 = 12.1%

See the [model answer](week_2_making_memories/example_answers.md#cache-and-amat-essay-practice-exam).

### 4. Magnetic disk

A disk spins at 5,400 RPM with 200 sectors of 512 bytes per track. Ignore seek time, rotational delay and overheads. (a) Find the time for one revolution. (b) Find the transfer time per sector and per byte. (c) Find the transfer rate in bytes/s, MB/s and MiB/s. (d) Evaluate three reasons why real performance differs, distinguishing rotational period, average rotational latency and sustained transfer rate.

- **One revolution:** 60 / 5400 = 0.01111 s = 11.11 ms
- **Per sector:** 11.11 / 200 = 0.0556 ms = 55.6 µs
- **Per byte:** 55.56 / 512 = 0.1085 µs = 108.5 ns
- **Bytes per revolution:** 200 × 512 = 102,400
- **Transfer rate:** 102,400 × 90 = 9,216,000 bytes/s = 9.216 MB/s = 8.789 MiB/s
- **Average rotational latency:** half a revolution = 5.56 ms

See the [model answer](week_3_building_a_system/example_answers.md#magnetic-disk-essay-practice-exam).

### 5. Round-robin scheduling

80 tasks each get 16 ms of useful time plus 4 ms of switching overhead. In a second case, 40 of them yield immediately and use only the 4 ms. (a) Find the cycle time and useful percentage. (b) Find one task's CPU share, repeat interval and frequency. (c) Repeat when 40 tasks yield, including overall useful utilisation. (d) Evaluate yielding and overhead, and propose two improvements.

| | All 80 active | 40 active, 40 yield |
| --- | --- | --- |
| Cycle time | 80 × 20 = 1600 ms | (40 × 20) + (40 × 4) = 960 ms |
| Share per active task | 16 / 1600 = 1% | 16 / 960 = 1.67% |
| Repeat interval | 1.6 s | 0.96 s |
| Repeat frequency | 1 / 1.6 = 0.625 Hz | 1 / 0.96 = 1.04 Hz |
| Overall useful utilisation | 1280 / 1600 = 80% | 640 / 960 = 66.7% |

**The key contrast:** each active task gets a larger share and runs more often, but overall useful utilisation falls, because switching overhead is a larger part of a shorter cycle.

See the [model answer](week_4_operating_system_concepts/example_answers.md#round-robin-scheduling-essay-practice-exam).
