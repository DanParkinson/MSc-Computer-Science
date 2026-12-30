# Week 2 - Key Takeaways

The short version for quick revision. Follow the links for detail.

## Lesson 1: Making Memories

### Module takeaways

- **Evolution of memory:** capacity and cost have improved enormously, but speed much less. Modern memory is made of chips mounted on modules such as DIMMs. [More](content.md#processor-memory-gap)
- **Volatile vs non-volatile:** volatile memory (SRAM, DRAM) loses its data without power. Non-volatile memory (ROM, PROM, EPROM, flash) keeps it. [More](content.md#volatile-vs-non-volatile-memory)
- **SRAM vs DRAM:** SRAM uses 6 transistors per bit and is fast but expensive, so it is used for cache. DRAM uses a capacitor and is cheap and dense, but slower and needs refreshing, so it is used for main memory. [More](content.md#sram-vs-dram)
- **Memory performance strategies:** combine fast and cheap memory in a hierarchy, and use burst mode, fast page mode or a wider bus to increase bandwidth. [More](content.md#improving-memory-performance)
- **Locality:** programs reuse the same items (temporal) and use items stored nearby (spatial). This is why caches work. [More](content.md#locality)
- **Future outlook:** systems will hold far more data, but moving it to the processor quickly will be the main limit. [More](content.md#processor-memory-gap)

### Also know

- **Cycle time vs access time:** access time is the wait for data after the address is received. Cycle time is the full time until the next access can start, so it limits the read rate. [More](content.md#access-time-latency-and-cycle-time)
- **Bandwidth:** (clock rate ÷ cycles per read) × bytes per read. [More](equations.md#memory-bandwidth)
- **Burst vs page mode:** burst reads consecutive locations. Page mode reads any columns in the same row, but is slightly slower. [More](content.md#improving-memory-performance)

## Lesson 2: The Performance Challenge

### Module takeaways

- **Role of cache:** a small, fast SRAM memory between the CPU and main memory. It keeps copies of frequently used data and instructions, so most requests avoid slow DRAM. [More](content.md#cache-memory)
- **Multilevel cache:** L1 is small and fast, while L2 and L3 are larger and slower. Together they give fast hits and few trips to main memory. [More](content.md#multilevel-cache)
- **Management policies:** mapping decides where a block goes, replacement decides what is removed, and the write policy decides when memory is updated. [More](content.md#cache-design)
- **Cache parameters:** larger caches, larger blocks and higher associativity can raise the hit rate, but may also increase hit time, miss penalty or cost. [More](content.md#effect-of-cache-parameters)
- **Cache-friendly code:** focus on inner loops, reuse data, and read arrays in the order they are stored. [More](content.md#cache-friendly-code)
- **Memory mountain:** a graph showing that read throughput falls as the working set or stride grows. Memory speed depends on the program. [More](content.md#memory-mountain)

### Also know

- **AMAT:** (hit rate × hit time) + (miss rate × miss time). Miss time includes the failed lookup. [More](equations.md#average-memory-access-time-amat)
- **Multilevel AMAT:** start with the level furthest from the CPU and work inwards. [More](equations.md#multilevel-cache)
- **AMAT is not system performance:** a 12% lower AMAT does not make the whole program 12% faster. [More](content.md#hit-rate-and-amat)
- **Write-through vs write-back:** write-through keeps memory up to date but is slower. Write-back is faster but can leave memory out of date. [More](content.md#write-policies)
- **Split L1 cache:** instructions and data can be fetched together, which reduces the von Neumann bottleneck. [More](content.md#split-and-unified-cache)

## Lesson 3: Errors, Mapping and Coherency

### Module takeaways

- **Types of memory error:** hard failures are permanent physical defects. Soft errors are random changes that do not damage the memory. [More](content.md#memory-errors)
- **Error correction (ECC):** extra check bits are stored with the data and compared when it is read. A common code corrects one wrong bit and detects two. [More](content.md#error-correcting-codes-ecc)
- **Memory mapping:** I/O device registers are given memory addresses, so programs read and write them like memory. [More](content.md#memory-mapped-io)
- **Future memory:** shrinking parts is getting harder because of physics, yield and heat. Stacked chips and DDR are ways forward. [More](content.md#future-memory-technology)
- **Reliability and performance:** ECC makes a system more dependable, but costs extra memory, circuitry and a small delay. [More](content.md#error-correcting-codes-ecc)

### Also know

- **Memory map sums:** end = start + size - 1, and the next region starts at end + 1. [More](equations.md#memory-map-calculations)
- **Alignment:** a 4-byte-aligned address ends in 0, 4, 8 or C in hexadecimal. A misaligned access may fault, be slower or affect the wrong I/O register. [More](content.md#alignment)
- **Address decoding:** upper bits choose the device and lower bits choose the location. Power-of-two regions make this simpler. [More](content.md#address-decoding)
- **Cache coherency:** cached copies of I/O registers or shared memory can become stale. Mark those regions as non-cacheable. [More](content.md#cache-coherency)
