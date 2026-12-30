# Week 2 - Example Answers

Practice questions based on the module's topics unless marked otherwise. For how to pick up marks, see [Practice exam](../practice_exam.md#how-to-pick-up-marks).

## Contents

- [Cache and AMAT essay (practice exam)](#cache-and-amat-essay-practice-exam)
- [Memory map essay (practice exam)](#memory-map-essay-practice-exam)
- [Memory map practice (module activity)](#memory-map-practice-module-activity)
- [Cache coherency in a safety system (exam style)](#cache-coherency-in-a-safety-system-exam-style)
- [How error correction improves reliability](#how-error-correction-improves-reliability)
- [Multilevel cache (exam style)](#multilevel-cache-exam-style)
- [Why cache management policies matter](#why-cache-management-policies-matter)
- [How cache parameters affect different workloads](#how-cache-parameters-affect-different-workloads)
- [How cache-friendly code improves performance](#how-cache-friendly-code-improves-performance)
- [DRAM performance (exam style)](#dram-performance-exam-style)
- [How the differences between volatile and non-volatile memory affect computer design](#how-the-differences-between-volatile-and-non-volatile-memory-affect-computer-design)
- [Why computers use both SRAM and DRAM](#why-computers-use-both-sram-and-dram)
- [How locality improves memory performance](#how-locality-improves-memory-performance)
- [How storage trends affect future systems](#how-storage-trends-affect-future-systems)

## Cache and AMAT essay (practice exam)

*Practice exam, question 3. Suggested length: 250-300 words in total across (c) and (d). The cache has a 92% hit rate and a 2-cycle lookup. A miss then needs a 6-cycle DRAM read and a 2-cycle cache fill, with no overlap.*

**(a) Find the hit time, miss time and AMAT.**

Hit time = 2 cycles

Miss time = lookup + DRAM read + cache fill = 2 + 6 + 2 = 10 cycles

AMAT = (hit rate × hit time) + (miss rate × miss time)

AMAT = (0.92 × 2) + (0.08 × 10) = 1.84 + 0.80 = **2.64 cycles**

**(b) Repeat for a 96% hit rate and find the percentage reduction.**

AMAT = (0.96 × 2) + (0.04 × 10) = 1.92 + 0.40 = **2.32 cycles**

Reduction = (2.64 - 2.32) / 2.64 × 100 = **12.1%**

**(c) Critically analyse how hit rate influences memory performance, and evaluate the improvement.**

Hit rate matters because a miss takes five times as long as a hit. Raising it from 92% to 96% seems small, but it halves the misses from 8% to 4%. This reduces AMAT by 12.1%.

The whole program will gain less. If memory access took 40% of run time, the saving would be only about 4.8%. The gain is most valuable in memory-bound programs and small in compute-bound ones.

The model is also simplified. It assumes fixed times, one cache level and no overlap. Real processors may continue working during a miss, which reduces its cost, while competition for memory can increase it.

**(d) Critically evaluate increasing cache capacity. Does a larger cache necessarily improve performance?**

A larger cache can hold more of the working set, so fewer requests reach slow DRAM. This helps when active data is reused but does not currently fit.

However, returns diminish. Once the working set fits, extra capacity removes few misses. A program that scans data once also gains little, because it has almost no reuse.

Larger caches are often slower to search, and this affects every access. If the lookup here rose from 2 to 3 cycles, AMAT at 96% would be (0.96 × 3) + (0.04 × 11) = 3.32 cycles. This is worse than the original 2.64, despite the higher hit rate. SRAM also adds cost, chip area and power, leaving less room for other components.

A larger cache is therefore not always better. It is justified only when the time saved on misses outweighs the slower lookup and added cost for the expected workload. Keeping L1 small and adding a larger L2 is often a better compromise.

**Key points:** the lookup is included in the miss time, units and working shown, original AMAT used as the denominator, misses halved, AMAT separated from system performance, limits of the model, diminishing returns, workload, latency, cost, area and power, judgement.

## Memory map essay (practice exam)

*Practice exam, question 2. Suggested length: 150-200 words in total across (c) and (d). Map the first 128 KB of a 32-bit byte address space, in the order ROM 32 KB, RAM 16 KB, Flash 16 KB, memory-mapped I/O 8 KB, then unused.*

**(a) Give the inclusive address ranges and capacities.**

End address = start address + size in bytes - 1

| Region | Start | End | Capacity | Size in hex |
| --- | --- | --- | --- | --- |
| ROM | 0x00000000 | 0x00007FFF | 32 KB | 0x8000 |
| RAM | 0x00008000 | 0x0000BFFF | 16 KB | 0x4000 |
| Flash | 0x0000C000 | 0x0000FFFF | 16 KB | 0x4000 |
| I/O | 0x00010000 | 0x00011FFF | 8 KB | 0x2000 |
| UNUSED | 0x00012000 | 0x0001FFFF | 56 KB | 0xE000 |

**(b) Calculate the allocated and unused capacity, and check the ranges.**

Allocated = 32 + 16 + 16 + 8 = 72 KB = 72 × 1,024 = **73,728 bytes**

Unused = 128 - 72 = 56 KB = 56 × 1,024 = **57,344 bytes**

Check: 73,728 + 57,344 = 131,072 bytes = 128 KB.

Each region starts one address after the previous region ends, so there are no gaps or overlaps. The map starts at 0x00000000 and ends at 0x0001FFFF, which is 131,072 - 1.

**(c) Critically analyse the importance of 4-byte alignment for the I/O registers.**

Each register is 4 bytes wide, so its address must be a multiple of 4, such as 0x00010000 or 0x00010004. On a 32-bit bus, the whole register can then be accessed in one transfer.

A read from 0x00010002 would cover parts of two registers. Some processors raise a fault, while others split it into two transfers. Splitting is only slower for ordinary memory, but riskier for I/O, where an access may clear a flag or trigger an action. Alignment is therefore essential for reliable device control, not just speed.

**(d) Critically evaluate two design considerations when allocating the regions.**

The first is decoding. Here, all four components are a power of two in size and start at a multiple of that size. Hardware can select each one by checking a few upper address bits, which keeps it simple and fast. The trade-off is that rounding sizes up can waste addresses.

The second is expansion. Packing regions together leaves one 56 KB free block, but RAM cannot grow in place because Flash follows it. Leaving gaps would allow growth, but split up the free space.

For a fixed embedded device, simple decoding should take priority. If upgrades are likely, space should be reserved beside RAM.

**Key points:** inclusive end addresses, KB and bytes, a check of the total, alignment linked to bus transfers, behaviour depends on the processor, I/O side effects, two considerations with a trade-off each, judgement.

## Memory map practice (module activity)

*Activity 2.4.4. These are my answers, not the module's. Other layouts can be valid if the question does not fix the order.*

**1. A 32 KB system with 4 KB ROM, 4 KB RAM and 8 KB Flash.** Addresses run from 0000h to 7FFFh.

| Region | Start | End | Size |
| --- | --- | --- | --- |
| ROM | 0000h | 0FFFh | 4 KB |
| RAM | 1000h | 1FFFh | 4 KB |
| Flash | 2000h | 3FFFh | 8 KB |
| Unused | 4000h | 7FFFh | 16 KB |

**2. A 1 MB system with 128 KB ROM, 512 KB RAM and three I/O devices with 8 registers each at the top.** This needs 20 address bits, so addresses run from 00000h to FFFFFh.

| Region | Start | End | Size |
| --- | --- | --- | --- |
| ROM | 00000h | 1FFFFh | 128 KB |
| RAM | 20000h | 9FFFFh | 512 KB |
| Unused | A0000h | FFFE7h | 393,192 bytes (384 KB - 24) |
| I/O device 1 | FFFE8h | FFFEFh | 8 bytes |
| I/O device 2 | FFFF0h | FFFF7h | 8 bytes |
| I/O device 3 | FFFF8h | FFFFFh | 8 bytes |

This assumes 8-bit registers. A real design might give each device a larger block to simplify decoding.

**3. Two 64 KB systems, each with 8 KB ROM and 32 KB RAM, sharing another 4 KB of RAM.** The shared RAM is at the top of system 1 and directly after the ROM in system 2.

| System 1 | Start | End | Size | System 2 | Start | End | Size |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ROM | 0000h | 1FFFh | 8 KB | ROM | 0000h | 1FFFh | 8 KB |
| RAM | 2000h | 9FFFh | 32 KB | **Shared RAM** | **2000h** | **2FFFh** | **4 KB** |
| Unused | A000h | EFFFh | 20 KB | RAM | 3000h | AFFFh | 32 KB |
| **Shared RAM** | **F000h** | **FFFFh** | **4 KB** | Unused | B000h | FFFFh | 20 KB |

The same shared byte has a different address in each system. F010h in system 1 is 2010h in system 2. The shared region should be non-cacheable, or one system may read stale data.

## Cache coherency in a safety system (exam style)

*A controller reads a memory-mapped gas sensor and sounds an alarm if the level is too high. A cache is added to improve performance.*

**(a) Explain how the cache could make the system unsafe.**

The sensor's register looks like a memory address, so its first value may be copied into cache. Later reads then hit in the cache and return that old value. If gas rises from 0.1 to 0.8, the CPU still sees 0.1 and the alarm stays silent. This is a stale cache entry. It happens because the sensor changes without the cache knowing.

**(b) Critically evaluate two ways to prevent this.**

The sensor's addresses can be marked as non-cacheable, so every read goes to the device. This fixes the problem directly and leaves the rest of memory cached. The cost is a slower read each time, but sensor reads are few compared with normal memory accesses. The region must also be set up correctly, as a mistake could bring the fault back unnoticed.

Alternatively, I/O can have a separate address space outside the cache. This makes accidental caching less likely, but only works if the processor supports it.

Write-through would not solve this problem. It keeps memory up to date when the CPU writes, but here the device changes the value.

Non-cacheable regions are the better choice for most systems because they are selective and work with memory-mapped I/O. Removing the cache completely would also be safe, but would slow the whole system without need.

**Key points:** stale entry explained as cause and effect, two solutions with trade-offs, why write-through fails, safety placed above speed, judgement.

## How error correction improves reliability

Memory errors are either hard failures or soft errors. A hard failure is permanent damage, such as a bit stuck at 1. A soft error is a random change, for example from an alpha particle, which leaves the memory undamaged.

ECC memory stores check bits with each word. When the word is read, the check bits are calculated again and compared with the stored ones. A Hamming code uses the result to find and correct a single wrong bit. Adding one more check bit allows two wrong bits to be detected as well, so the system can report the problem instead of using bad data.

The distinction affects the response. A soft error is solved by rewriting the correct value. A hard failure returns, so ECC only hides it until the memory is replaced or that location is no longer used. Logging repeated errors helps to tell them apart.

ECC has costs. Protecting 64 bits this way takes 8 extra bits, or 12.5% more memory, along with more circuitry and a small delay. It also has limits, as larger errors may not be corrected.

It is therefore worthwhile in servers and safety-critical systems, where a wrong value could cause serious harm. In a cheap device that can safely restart, simple parity or no protection may be enough.

**Key points:** both error types, how check bits work, correction vs detection, different responses, overhead with a figure, judgement by system.

## Multilevel cache (exam style)

*A processor has a 1-cycle L1 cache with an 80% hit rate, a 2-cycle L2 cache with a 90% hit rate, and 5-cycle main memory. A miss includes the failed lookup at each level.*

**(a) Calculate AMAT with L2 only, then with both levels.**

L2 only = (0.9 × 2) + (0.1 × (2 + 5)) = 1.8 + 0.7 = 2.5 cycles

Both levels = (0.8 × 1) + (0.2 × (1 + 2.5)) = 0.8 + 0.7 = 1.5 cycles

**(b) Critically analyse how multiple levels balance speed and efficiency.**

One cache cannot be both very fast and very large. Several levels divide the work. L1 is kept small so that most requests finish in one cycle. L2 is slower but larger, so it catches many of the requests that L1 misses. Only 2% of requests (0.2 × 0.1) now reach main memory, and AMAT falls from 5 cycles with no cache to 1.5.

On-chip cache also reduces bus traffic. While the CPU works from its cache, an I/O device can use main memory. If L1 is split, an instruction and data can be fetched together, which eases the von Neumann bottleneck. It is not removed, because misses still share the path to memory.

**(c) Critically evaluate whether adding a third level would be worthwhile.**

An L3 cache would help if many requests miss in L2 and main memory is much slower. In a modern processor, main memory may take about 200 cycles, so avoiding even a few accesses saves a lot of time. A shared L3 also lets cores use common data.

Here the benefit would be small. Only 2% of requests reach memory, and each costs just 5 cycles, so removing them all would save at most 0.1 cycles per access. L3 would also add chip area, power and another lookup before memory. It is therefore not justified in this system, but would be in one with much slower memory or larger working sets.

**Key points:** work from the outer level inwards, role of each level, bus traffic, bottleneck reduced rather than removed, a numerical argument in (c), judgement.

## Why cache management policies matter

A cache is much smaller than main memory, so it needs rules for where data goes, what is removed and how changes are saved. Poor choices can lose much of the benefit of having a cache.

The mapping policy decides where a block can be placed. Direct mapping is simple and fast, but two active blocks that share a set will repeatedly replace each other. Set-associative mapping reduces these conflicts by offering several lines, at the cost of more circuitry and possibly a longer hit time.

The replacement policy decides what to remove. LRU suits programs with temporal locality because it keeps recently used data, but it needs tracking circuits. Random replacement is cheaper but may remove useful data, which raises the miss rate.

The write policy affects both speed and correctness. Write-through keeps memory up to date but sends every write to slow memory. Write-back is faster for repeated writes, but memory may hold an old value. If an I/O device reads that value, the system may produce the wrong result unless coherency is managed.

For a general-purpose processor, set-associative mapping with write-back is a sensible balance, as most programs reuse data. A simple embedded system may prefer direct mapping and write-through, because lower cost and simpler behaviour can matter more than peak speed.

**Key points:** purpose of each policy, a trade-off for each, effect of poor choices on miss rate and correctness, coherency, judgement by workload.

## How cache parameters affect different workloads

Cache size, block size and associativity all affect the hit rate, but they also affect hit time, miss penalty and cost. The best choice depends on how a program uses memory.

A larger cache helps when the working set does not yet fit. Once it fits, more capacity adds delay and power use for little gain. Larger blocks help programs that read data in order, such as video processing, because each miss also loads the next items. For scattered access, much of the block is wasted. Fewer blocks fit in the cache, and each takes longer to load.

Higher associativity helps when several active blocks compete for the same set. It gives little benefit if conflicts are rare, and the extra comparisons can slow every hit.

These effects explain why processors combine different designs. L1 is small because its hit time affects almost every access. L3 is larger and may be more associative, because avoiding a long trip to memory is worth a slower lookup. Parameters should therefore be tested against realistic workloads rather than simply increased.

**Key points:** benefit and cost of each parameter, workload examples, effect on hit time and miss penalty as well as hit rate, different priorities for L1 and L3, judgement.

## How cache-friendly code improves performance

Cache-friendly code uses memory in a way that produces more hits. It reuses a small working set, which improves temporal locality, and reads neighbouring items in order, which improves spatial locality.

For example, C stores two-dimensional arrays row by row. If a block holds four items, reading across a large array's rows misses once and then hits three times, so the miss rate is 25%. Reading down the columns can miss every time. Bryant measured the row version as 25 times faster on one computer, although both versions do the same calculation.

The memory mountain shows this effect as a graph of read throughput against working set size and stride. Throughput drops as the working set outgrows each cache level, and falls as the stride increases. On the Core i7 shown, it ranges from over 14 GB/s to 0.9 GB/s. Memory performance is therefore not a single figure, but depends on the program.

There are limits. The gain is small if the data already fits in cache or if calculation takes most of the time. Some problems need scattered access, and heavy tuning can make code harder to maintain. It is best to measure first, then improve the inner loops that take the most time.

**Key points:** both types of locality, array example with miss rates, both axes of the memory mountain, figures, limits, judgement.

## DRAM performance (exam style)

*A DRAM runs at 1600 MHz with a 64-bit bus. A single read takes 7 cycles: row, column, two waits, read and two idle. In burst mode, four consecutive reads share one address and one idle period.*

**(a) Calculate the average cycles per read and the bandwidth for single reads and for bursts of four.**

Bytes per read = 64 / 8 = 8 bytes.

Single reads: 7 cycles per read.

Bandwidth = (1600 × 10⁶ / 7) × 8 ≈ 1,829 million bytes/s

Burst: 2 address + 2 wait + 4 read + 2 idle = 10 cycles for 4 reads, so 10 / 4 = 2.5 cycles per read.

Bandwidth = (1600 × 10⁶ / 2.5) × 8 = 5,120 million bytes/s

**(b) Burst mode can be used for 70% of reads. Calculate the average cycles per read, the bandwidth and the speedup over single reads.**

Average = (0.7 × 2.5) + (0.3 × 7) = 1.75 + 2.1 = 3.85 cycles per read

Bandwidth = (1600 × 10⁶ / 3.85) × 8 ≈ 3,325 million bytes/s

Speedup = 7 / 3.85 ≈ 1.82

**(c) Critically analyse why the real gain is lower than burst mode's best case.**

Burst mode is 2.8 times faster than single reads, but the mixed workload gains only 1.82 times. The 30% of reads that cannot use bursts account for 2.1 of the 3.85 cycles, so the slower reads dominate the average. This is the same effect as Amdahl's Law.

The gain depends on spatial locality. Sequential code and arrays suit bursts, whereas jumps and scattered data end them early. A von Neumann system also switches the shared bus between instructions and data, which interrupts sequences further. The calculation is simplified too, as it ignores refresh and assumes every burst is fully used.

**(d) Critically evaluate two ways to improve performance further.**

Fast page mode sends the row address once, then a new column address for each read. It could speed up reads that are scattered within one row, which burst mode cannot. However, it is slower than burst mode for consecutive data, and gains nothing when the row changes often.

An SRAM cache would keep recently used data close to the processor, avoiding many DRAM reads altogether. This could give a larger gain where data is reused, but SRAM costs more and takes up chip area. It helps little if each item is read only once.

For a general workload, a cache is the better choice because it reduces latency as well as demand for bandwidth. The two can also be combined, with burst mode used to fill the cache quickly.

**Key points:** correct units, weighted average, slow reads dominating, locality, limits of the model, a trade-off for each method, judgement.

## How the differences between volatile and non-volatile memory affect computer design

Volatile memory, such as SRAM and DRAM, loses its contents without power. Non-volatile memory, such as ROM and flash, keeps them. This difference means that most computers need both.

Main memory is empty when a computer is switched on, so the start-up code must be held in non-volatile memory. Programs are then loaded from storage into DRAM, because volatile memory is much faster to read and write. The cost is that unsaved work is lost if power fails, so important data must be saved to storage.

The type of non-volatile memory also matters. ROM suits an implanted medical device because its program cannot be altered by accident or by an attacker. However, it is expensive to design and cannot be updated. Flash allows a smart TV to receive new firmware remotely, but this also creates a security risk.

Design is therefore a balance between speed, permanence, cost and security. Volatile memory suits active data, while the best non-volatile type depends on whether the content should ever change.

**Key points:** definitions, start-up code, speed vs persistence, ROM and flash examples, security trade-off, judgement.

## Why computers use both SRAM and DRAM

SRAM stores each bit in six transistors. It is fast and needs no refreshing, but its large cells make it expensive and limit its capacity. DRAM stores each bit as charge in a small capacitor. Its cells are smaller, so it is cheaper and denser. However, it is slower, and its charge must be refreshed regularly.

Using only SRAM for main memory would be fast, but too expensive and bulky. Using only DRAM would be affordable, but the CPU would often wait. Computers therefore use a small SRAM cache with a large DRAM main memory.

This works because programs show locality. If most requests are found in the cache, average performance is close to SRAM while the cost per byte stays close to DRAM. The benefit falls when a program uses more active data than the cache can hold, or rarely reuses its data.

The combination is therefore the best choice for general-purpose computers. A small real-time system may instead use only SRAM, because predictable speed can matter more than capacity.

**Key points:** cell design linked to speed, density and cost, refresh, why neither is enough alone, role of locality, when it fails, judgement.

## How locality improves memory performance

Locality is the tendency of programs to use the same or nearby memory addresses within a short time. Temporal locality means that a recently used item is likely to be used again. Spatial locality means that items near it are likely to be needed soon.

Memory systems use both. A cache keeps recently used items and loads neighbouring data with them. If the program then requests that data, it avoids a slow DRAM access. Burst mode uses spatial locality by returning consecutive locations after a single address.

The benefit depends on how a program is written. C stores two-dimensional arrays row by row, so reading across rows uses consecutive addresses. Reading down columns jumps through memory and wastes much of the data loaded into the cache. Both methods give the same result, but the first is usually faster for large arrays.

Locality is not guaranteed. A program that searches a large list once has good spatial locality but little temporal locality, while one that follows scattered links may have little of either. Memory hierarchies therefore improve most programs, but not equally.

**Key points:** both types defined, how cache and burst mode use them, array example, when locality is weak, judgement.

## How storage trends affect future systems

Storage has become far cheaper and larger, but its speed has improved much less. Between 1985 and 2015, the cost of DRAM per megabyte fell by a factor of 44,000, while its access time improved only 10 times. CPU cycle times improved about 500 times over the same period.

Future systems will therefore be able to hold and process much larger datasets. However, the processor may spend more of its time waiting for data. Multicore processors add to this, because several cores request data at once and compete for bandwidth.

Designers can respond with larger or additional levels of cache, wider memory links and memory placed closer to the processor. Each has a cost in chip area, power or money. Software must also be designed to reuse data and access it in order.

Capacity growth may also slow. Smaller transistors are harder to make reliably, and more faulty chips raise the cost. Stacking chips adds capacity without shrinking them, but traps heat.

The main challenge is therefore likely to be moving data efficiently rather than storing it. Improvements in capacity alone will not make systems faster.

**Key points:** cost and speed trends with figures, processor-memory gap, bandwidth with multicore, hardware and software responses, trade-offs, judgement.
