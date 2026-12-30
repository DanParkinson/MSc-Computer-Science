# 2. Memory and Cache

## Memory types

| | SRAM | DRAM |
| --- | --- | --- |
| Built from | 6 transistors per bit | A capacitor and a transistor |
| Speed | Fast | Slower, and needs refreshing |
| Cost | High | Low |
| Used for | Cache | Main memory |

- **Volatile** memory loses data without power (SRAM, DRAM). **Non-volatile** keeps it (ROM, flash).
- **Access time** is the wait for data. **Cycle time** is the wait until the next access can start, so it limits the read rate.
- **Burst mode** reads locations in order. **Fast page mode** reads any column in the same row.
- **Processor-memory gap:** CPUs improved faster than memory, so memory often limits speed.

**Detail:** [SRAM vs DRAM](../week_2_making_memories/content.md#sram-vs-dram) · [Improving memory performance](../week_2_making_memories/content.md#improving-memory-performance)

## Why cache works

- **Temporal locality:** items used recently are likely to be used again.
- **Spatial locality:** nearby items are likely to be used soon.
- **Hierarchy:** L1 is small and fast. L2 and L3 are larger and slower. Main memory is slowest.
- **AMAT** is the average memory access time. Small changes in hit rate matter when a miss is expensive.
- **A 12% lower AMAT does not make the program 12% faster.** The CPU also does other work.

**Detail:** [Locality](../week_2_making_memories/content.md#locality) · [AMAT](../week_2_making_memories/equations.md#average-memory-access-time-amat) · [Model essay](../week_2_making_memories/example_answers.md#cache-and-amat-essay-practice-exam)

## Cache design

| Mapping | Strength | Weakness |
| --- | --- | --- |
| **Direct mapped** | Simple and fast | Blocks sharing a line replace each other |
| **Set associative** | Fewer conflicts at moderate cost | More circuitry |
| **Fully associative** | A block can go anywhere | Must compare every tag |

| Change | Gain | Cost |
| --- | --- | --- |
| Larger cache | Higher hit rate | Longer hit time, area, power |
| Larger blocks | Uses spatial locality | Fewer lines, higher miss penalty |
| Higher associativity | Fewer conflict misses | More logic |

- **LRU** replaces the item unused for longest. It works well, but must track use.
- **Write-through** keeps memory up to date, but is slower.
- **Write-back** is faster, but memory can be out of date.
- **Coherency:** cached copies can become stale. Mark I/O registers as non-cacheable.
- **Diminishing returns:** once the working set fits, a larger cache removes few misses.

**Detail:** [Cache design](../week_2_making_memories/content.md#cache-design)

## Cache-friendly code

- Improve the inner loops first.
- Read arrays in the order they are stored.
- Speed falls as the **stride** or **working set** grows. The memory mountain shows this.

**Detail:** [Cache-friendly code](../week_2_making_memories/content.md#cache-friendly-code)

## Memory maps

- **End = start + size - 1.** The next region starts at end + 1.
- **1 KB = 0x400. 4 KB = 0x1000. 64 KB = 0x10000.**
- **Memory-mapped I/O:** device registers have memory addresses.
- **4-byte alignment:** the address ends in 0, 4, 8 or C. A misaligned access may fault, be slower or affect the wrong register.
- **Power-of-two regions** make decoding simple. Upper bits choose the device, and lower bits choose the location.

**Detail:** [Memory maps](../week_2_making_memories/content.md#memory-maps) · [Model essay](../week_2_making_memories/example_answers.md#memory-map-essay-practice-exam)

## Memory errors

- **Hard failure:** permanent defect. **Soft error:** random change with no damage.
- **ECC** stores check bits. SEC-DED corrects one wrong bit and detects two.
- **Trade-off:** 64 data bits need 8 check bits, which is 12.5% more memory.

**Detail:** [Memory errors](../week_2_making_memories/content.md#memory-errors)
