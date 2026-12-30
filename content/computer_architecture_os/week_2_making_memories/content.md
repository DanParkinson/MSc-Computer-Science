# Week 2 - Making Memories

**Other files:** [Key takeaways](key_takeaways.md) · [Equations](equations.md) · [Example answers](example_answers.md) · [Quiz](quiz.md) · [Practice exam](../practice_exam.md)

## Contents

- **[Memory hierarchy](#memory-hierarchy)**: [Processor-memory gap](#processor-memory-gap) · [Choosing memory](#choosing-memory)
- **[Cache memory](#cache-memory)**: [Hit rate and AMAT](#hit-rate-and-amat) · [Multilevel cache](#multilevel-cache) · [Split and unified cache](#split-and-unified-cache)
- **[Cache design](#cache-design)**: [Lines, blocks and sets](#lines-blocks-and-sets) · [Mapping](#cache-mapping) · [Replacement policies](#replacement-policies) · [Write policies](#write-policies) · [Coherency](#cache-coherency) · [Effect of parameters](#effect-of-cache-parameters)
- **[Memory maps](#memory-maps)**: [Memory-mapped I/O](#memory-mapped-io) · [Address decoding](#address-decoding) · [Alignment](#alignment) · [Design considerations](#memory-map-design-considerations)
- **[Memory errors](#memory-errors)**: [Error-correcting codes](#error-correcting-codes-ecc)
- **[Locality](#locality)**
- **[Cache-friendly code](#cache-friendly-code)**: [Memory mountain](#memory-mountain)
- **[SRAM vs DRAM](#sram-vs-dram)**
- **[DRAM timing](#dram-timing)**: [Access time, latency and cycle time](#access-time-latency-and-cycle-time) · [Wait states](#wait-states)
- **[Improving memory performance](#improving-memory-performance)**: [Burst mode](#burst-mode) · [Fast page mode](#fast-page-mode) · [Memory width](#memory-width)
- **[Volatile vs non-volatile memory](#volatile-vs-non-volatile-memory)**: [Types of non-volatile memory](#types-of-non-volatile-memory)
- **[Future memory technology](#future-memory-technology)**
- **[Physical vs virtual memory](#physical-vs-virtual-memory)**

## Memory hierarchy

No single memory is fast, large and cheap, so computers combine several types in layers.

| Level | Technology | Typical access time | Cost per byte | Capacity |
| --- | --- | --- | --- | --- |
| Registers | Inside the CPU | Within a clock cycle | Highest | Smallest |
| Cache | SRAM | About 1 ns | High | KB to MB |
| Main memory | DRAM | About 20 ns | Low | GB |
| SSD | Flash | Between DRAM and disk | Lower | Hundreds of GB or more |
| Hard disk | Magnetic | Several ms | Lowest | TB |

SRAM and DRAM times are 2015 figures from Bryant. Use them for scale only.

**The aim:** nearly the speed of the fastest level, at nearly the cost per byte of the cheapest.

**Why it works:** [locality](#locality). Programs use a small part of their code and data most of the time, so that part can be kept in fast memory.

**When it does not help:** a program that reads each item once from a huge dataset gains little from keeping old items nearby.

### Processor-memory gap

CPUs became faster much more quickly than memory did. Improvement from 1985 to 2015:

| Technology | Speed improved by | Cost per byte fell by |
| --- | --- | --- |
| CPU (cycle time of one core) | 500 times | - |
| SRAM | 115 times | 116 times |
| DRAM | 10 times | 44,000 times |
| Hard disk | 25 times | Over 3 million times |

- **It is much easier to increase density, and so cut cost, than to reduce access time.**
- **Effect:** memory is huge and cheap, but the CPU waits for more cycles to use it.
- **Multicore changed the problem:** several cores now request data at once, so bandwidth matters as well as latency.
- **Main response:** SRAM caches between the CPU and DRAM.

**What this means for future systems:** they can hold far more data, but moving it will be the limit. This favours larger caches, wider and faster memory links, and programs written with good locality.

### Choosing memory

| Need | Suitable choice | Trade-off |
| --- | --- | --- |
| Highest speed, small capacity | SRAM | Expensive, takes more chip area |
| Large, affordable main memory | DRAM | Slower, needs refreshing |
| High speed at reasonable cost | DRAM with an SRAM cache | More complex. Depends on locality |
| Keep data without power, updatable | Flash | Slower than DRAM, especially to write |
| Content that must never change | ROM | High design cost, cannot be updated |

**Comparing memory modules:** look at capacity, frequency, latency, bus width and price. A higher frequency does not guarantee better performance, because latency and the access pattern matter too. Use benchmarks that resemble the workload.

DRAM is sold on small circuit boards such as **DIMMs**, which plug into the motherboard and are easy to upgrade.

## Cache memory

**Cache** is a small, fast SRAM memory that keeps copies of the main memory contents used most often. It sits between the CPU and slower DRAM.

```text
CPU  --->  Cache (SRAM)  --hit-->   data returned quickly
                |
               miss
                v
           Main memory (DRAM)  --->  data returned, and copied into cache
```

| Term | Meaning |
| --- | --- |
| **Hit** | The data is in the cache |
| **Miss** | It is not, so the next level must be read |
| **Hit rate** | Fraction of accesses that hit |
| **Miss rate** | 1 - hit rate |
| **Hit time** | Time to get data from the cache |
| **Miss penalty** | **Extra** time needed because of a miss |
| **Miss time** | Hit time (the failed lookup) + miss penalty |
| **AMAT** | Average memory access time |
| **Working set** | The code and data a program is currently using often |
| **Cache controller** | The circuit that checks the cache and copies data into it |

**Why it works:** [locality](#locality). If about 10% of memory gets 90% of the accesses, a cache holding that 10% can serve most requests.

**Why not make all memory SRAM?** Cost. From the chapter's 4 GB example, with made-up prices:

| Option | Cost | Average read |
| --- | --- | --- |
| DRAM only | $200 | 5 cycles |
| 512 MB SRAM cache + 4 GB DRAM | $300 | 3.5 cycles |
| SRAM only | $800 | 3 cycles |

The cache gives most of the speed for much less than the SRAM price. This is a strong **cost-performance trade-off**.

**Limits of cache:**

- **It reduces the von Neumann bottleneck but does not remove it.** Every miss still uses main memory.
- **It depends on the workload.** Searching 10 million items once reuses nothing, so the cache gives little benefit from reuse.
- **It can make things worse.** A miss costs the lookup as well as the memory read. If the hit rate is too low, having no cache would be faster. See [break-even hit rate](equations.md#break-even-hit-rate).
- **Timing is less predictable**, which matters in real-time systems.

### Hit rate and AMAT

$$\text{AMAT} = (\text{hit rate} \times \text{hit time}) + (\text{miss rate} \times \text{miss time})$$

With a 90% hit rate, a 2-cycle cache and 5-cycle memory: $(0.9 \times 2) + (0.1 \times 7) = 2.5$ cycles. See [AMAT](equations.md#average-memory-access-time-amat).

**Small changes in a high hit rate matter.** Going from 92% to 96% looks minor, but it **halves** the misses.

**AMAT is not system performance.** It ignores computing time, I/O, overlapping operations and variation in miss times. A 12% lower AMAT gives a smaller gain for the whole program.

### Multilevel cache

One cache cannot be both very fast and very large, so systems use several levels.

| Level | Usual position | Core i7 example (Bryant) | Access time |
| --- | --- | --- | --- |
| **L1** | In each core | 32 KB instruction + 32 KB data | 4 cycles |
| **L2** | In each core | 256 KB, unified | 10 cycles |
| **L3** | Shared by all cores | 8 MB, unified | 40-75 cycles |
| Main memory | Off chip | GB | About 200 cycles |

- **L1 is small** so that hits are fast. **L2 and L3 are larger** so that fewer requests reach main memory.
- **The module's two-level examples** use on-chip cache as L1 and external cache as L2. Modern chips often hold every level.
- **Effect in the lecture:** 5 cycles with no cache, 2.5 with external cache, 1.5 with on-chip cache as well. See [multilevel cache](equations.md#multilevel-cache).

**Benefits of on-chip cache:** single-cycle access is possible, its width can match the CPU, and the external bus is left free. While the CPU uses its cache, I/O devices can use memory or talk to each other. This **concurrency** improves throughput.

**Trade-offs:** more chip area, power and complexity. Each extra level gives a smaller gain, and data missing from every level is delayed by each lookup.

### Split and unified cache

| | Split (i-cache and d-cache) | Unified |
| --- | --- | --- |
| Holds | Instructions and data separately | Both together |
| Strength | Both can be read at once. Each can be tuned for its own use | Space is shared as needed |
| Weakness | Space in one cannot be used by the other | Instructions and data compete |
| Typical level | L1 | L2 and L3 |

A split cache makes the CPU behave more like a **Harvard architecture** on chip. If each half misses 10% of the time, and misses are independent, both miss together only 1% of the time. The von Neumann bottleneck then appears only when both need the external bus.

## Cache design

### Lines, blocks and sets

```text
One line:   | valid | dirty |  tag  |  block of data (for example 16 words)  |
```

| Term | Meaning |
| --- | --- |
| **Block** | A fixed group of neighbouring words moved together. Uses spatial locality |
| **Line** | A place in the cache that holds one block, its tag and its status bits |
| **Set** | A group of one or more lines where a given block may be placed |
| **Tag** | The part of the address stored to identify the block |
| **Valid bit** | Shows that the line holds real data |
| **Dirty bit** | Shows that the data has changed and must be written back to memory |

**Why use blocks:** one tag covers many words, which saves storage, circuitry and power. A 32-bit word with its own 32-bit address needs 64 bits. A 16-word block sharing one tag needs only about 34 bits per word. See [tag storage](equations.md#tag-storage).

### Cache mapping

The **mapping policy** decides where a block can be placed.

| Mapping | Structure | Strength | Weakness |
| --- | --- | --- | --- |
| **Direct mapped** | Many sets, 1 line each | Simple, cheap, fast lookup | Blocks sharing a set keep replacing each other |
| **Set associative** | Many sets, several lines each | Fewer conflicts at moderate cost | More circuitry than direct mapped |
| **Fully associative** | 1 set containing every line | A block can go anywhere | Every tag must be compared, so costly for large caches |

An **8-way** set-associative cache has 8 lines per set.

**Conflict miss:** a miss caused by too many active blocks sharing a set. **Thrashing** is when they repeatedly replace each other.

**How an address is split** (Chapter 5 example: 32-bit address, 16 sets, 16 words per block):

```text
|        TAG (24 bits)        |  SET (4 bits)  |  INDEX (4 bits)  |
  is this the right block?       which set?        which word?
```

1. Use the **set** bits to choose a set.
2. Compare the **tag** with the tag of each valid line in the set.
3. If one matches, it is a hit. Use the **index** bits to choose the word.

**Watch the wording:** Chapter 5 uses "index" for the word within the block. Many other books call that the **offset**, and use "index" for the set number.

### Replacement policies

When there is no free place, the **replacement policy** chooses what to remove.

| Policy | Removes | Strength | Weakness |
| --- | --- | --- | --- |
| **LRU** (least recently used) | The item unused for longest | Uses temporal locality well | Must track when items were used |
| **LFU** (least frequently used) | The item used least often | Keeps popular items | Must keep a tally. Old favourites can stay too long |
| **FIFO** (first in, first out) | The oldest item | Simpler tracking | Can remove an item still in heavy use |
| **Random** | Any item | No tracking circuits | May remove something useful |

A direct-mapped cache has no choice to make, because each block has only one possible line.

**If chosen badly:** useful data is removed and soon needed again, so the miss rate rises.

### Write policies

| | Write-through | Write-back (delayed write-back) |
| --- | --- | --- |
| Main memory updated | On every write | Only when the changed line is removed |
| Speed | Every write has a memory cost | Repeated writes stay in the fast cache |
| Bus traffic | High | Low |
| Memory up to date? | Always | Not always |
| Complexity | Simpler | Needs a dirty bit |
| Drawback | Slow for frequent writes | Removing a dirty line needs a memory write |

A **write buffer** reduces the write-through delay by holding writes while the CPU continues.

**Choose write-back** for programs that write the same data often, and for lower cache levels, where transfers are slow. **Choose write-through** where simplicity or up-to-date memory matters more.

### Cache coherency

Memory is **coherent** when every part of the system sees the same, latest value. An out-of-date copy in cache is called a **stale** entry.

| Problem | What happens |
| --- | --- |
| **Stale I/O value** | A device register changes, but the CPU keeps reading the old copy from cache |
| **Stale shared data** | One CPU changes shared memory, but another keeps using its cached copy |
| **Out-of-date memory** | A write-back cache holds the new value, so other devices read the old one from memory |

**Example:** a gas sensor reads 0.1, which is safe, and the value is cached. Gas rises to 0.8, but the CPU still reads 0.1 from cache. The alarm never sounds.

**Ways to prevent it:**

| Method | How it helps | Trade-off |
| --- | --- | --- |
| **Non-cacheable regions** | The CPU always reads the real device or shared memory | Every access is slower |
| **Direct I/O addressing** | Keeps I/O outside the cached address space | Needs CPU support |
| **Write-through** | Keeps main memory up to date | More bus traffic. Does **not** fix a stale copy in another cache |

**Best practice:** make only I/O and shared regions non-cacheable, so everything else still benefits from cache.

### Effect of cache parameters

| Change | Benefit | Cost | Suits |
| --- | --- | --- | --- |
| **Larger cache** | Higher hit rate | Longer hit time, more area, power and money | Working sets that do not fit at present |
| **Larger blocks** | Better use of spatial locality | Fewer lines, higher miss penalty | Sequential access |
| **Higher associativity** | Fewer conflict misses | More tags and logic, can increase hit time | Data that competes for the same sets |
| **Write-back** | Less memory traffic | More complex, coherency problems | Frequent writes |

**Diminishing returns:** once the working set fits, making the cache larger adds cost and delay but removes few misses.

**No setting is best for every program.** Designers test with realistic workloads. L1 is designed for a short hit time, while lower levels are designed to avoid the high cost of going to main memory.

## Memory maps

A **memory map** shows which device or memory uses each range of addresses. It is normally drawn in hexadecimal.

**Example from the lecture:** a 16-bit system, 0000h to FFFFh (64 KB), with 4 KB ROM and 32 KB DRAM.

```text
0000h  +---------------------+
       | ROM     4 KB        |
0FFFh  +---------------------+
1000h  | DRAM    32 KB       |
8FFFh  +---------------------+
9000h  | Unused              |
EFFFh  +---------------------+
F000h  | I/O device 1        |   F000h-F007h, 8 locations
F100h  | I/O device 2        |   F100h-F107h, 8 locations
FFFFh  +---------------------+   gaps between the devices are unused
```

**To build one:** place each region in order. End address = start + size - 1, and the next region starts at end + 1. See [memory map calculations](equations.md#memory-map-calculations).

| Region | Why it is there |
| --- | --- |
| **ROM** | Holds start-up code. Often at address 0, so code is available at power-on |
| **RAM** | Holds running programs and data |
| **Flash** | Holds updatable firmware |
| **I/O** | Control, status and data registers of devices |
| **Unused** | Free for expansion |

**Cache does not normally appear as its own region.** It holds copies of data from other addresses.

**Why maps matter:** programmers need the correct addresses to control devices. Designers use maps to find overlaps, plan expansion and see which regions must not be cached.

### Memory-mapped I/O

With **memory-mapped I/O**, device registers have memory addresses, so the CPU reads and writes them as if they were memory. For example, reading F000h might return the last key pressed.

| | Memory-mapped I/O | Direct I/O addressing |
| --- | --- | --- |
| Address space | Shared with memory | Separate |
| Strength | Uses ordinary memory reads and writes | Uses no memory addresses, and stays outside the cache |
| Weakness | Uses up memory addresses, and must not be cached | The CPU must support a separate space |

### Address decoding

**Address decoding** is how hardware uses an address to select a device. The **upper** bits choose the device, and the **lower** bits choose the location inside it.

**Decoding is simplest when** each region's size is a power of two and it starts at a multiple of its own size. Only a few upper bits then need checking.

**Repeated registers:** a device is often given a larger block than it needs, because checking fewer bits needs less hardware. Its registers then repeat through the block. A device with 3 registers repeats every 4 locations, with one unused.

- **Benefit:** simpler, cheaper hardware.
- **Cost:** wasted address space. The programmer just uses the first copy.

### Alignment

An address is **4-byte aligned** if it is a multiple of 4. Its last hexadecimal digit is **0, 4, 8 or C**, and its lowest two bits are 00.

**Why 32-bit registers need it:** a 32-bit bus moves 4 bytes in one transfer. An aligned register fits in one transfer, but a misaligned access covers parts of two neighbouring words.

**What a misaligned access may do** depends on the processor and bus:

- Raise a fault.
- Split into two slower transfers.
- Use the wrong address or return wrong data.

**It is worse for I/O than for memory.** Reading or writing a register can cause an action, so a split access could affect two registers or read a value that is changing.

**Trade-off:** alignment is faster and simpler, but can leave unused bytes.

### Memory map design considerations

| Consideration | Benefit | Trade-off |
| --- | --- | --- |
| Power-of-two sizes and aligned starts | Simple, fast decoding | May waste addresses |
| Space left beside regions that may grow | Expansion without moving addresses used by software | Leaves gaps, so free space is split up |
| Regions packed together | One large free area | Middle regions cannot grow in place |
| I/O kept in one area | Easy to mark as non-cacheable | Uses part of the memory address space |
| ROM at the start-up address | Code is ready at power-on | Fixes part of the map |

## Memory errors

| | Hard failure | Soft error |
| --- | --- | --- |
| What it is | Permanent physical defect | Random change to stored data, with no damage |
| Causes | Manufacturing defects, wear, harsh conditions | Power supply problems, alpha particles, interference |
| Effect | Bits stuck at 0 or 1, or switching erratically | One wrong value |
| Response | Replace the memory or stop using that location | Correct the value and carry on |

**Why the difference matters:** ECC can correct a single wrong bit from either type. A soft error is gone once the correct value is rewritten. A hard failure keeps returning and uses up the code's ability to correct, so one more error in that word may be uncorrectable.

**Ways to handle errors:**

| Method | What it does | Limit |
| --- | --- | --- |
| **Parity** | One extra bit shows that an odd number of bits changed | Cannot correct, and misses two-bit errors |
| **ECC memory** | Detects and corrects errors during use | Extra memory, circuitry and delay |
| **Power-on self-test** | Writes and reads test patterns at start-up. Faulty locations may be marked unusable | Finds hard failures only, and only at start-up |

### Error-correcting codes (ECC)

An **error-correcting code** stores extra **check bits** with each word of data.

```text
Write:  data ----------------------> stored data
          +---> calculate code ----> stored check bits

Read:   stored data ---> calculate new check bits
                              |
        stored check bits --> compare (XOR) ---> syndrome
```

The **syndrome** is the result of comparing the old and new check bits. There are three outcomes:

1. **No error:** send the data.
2. **Correctable error:** fix it, then send the data.
3. **Uncorrectable error:** report it.

| Code | Can do |
| --- | --- |
| **SEC** (single-error-correcting) | Correct one wrong bit |
| **SEC-DED** (single-error-correcting, double-error-detecting) | Correct one wrong bit and detect two. Needs one more check bit |

The **Hamming code** is the simplest ECC. Its syndrome gives the position of the wrong bit. See [Hamming code](equations.md#hamming-code).

**Why SEC-DED is preferred:** with SEC alone, two wrong bits can look like one error somewhere else. The "correction" then adds a third error.

**Trade-offs:** 64 data bits need 8 check bits for SEC-DED, so memory is 12.5% larger. ECC also adds cost, complexity and a small delay. Wider words need proportionally fewer check bits.

**When it is worth it:** servers and safety-critical systems, where a wrong value could cause serious harm. A low-cost device that can simply restart may not need it.

## Locality

Programs tend to reuse data and instructions, and to use ones stored close together. This is the **principle of locality**.

| Type | Meaning | Example |
| --- | --- | --- |
| **Temporal** (time) | Something used once is likely to be used again soon | A running total updated in a loop |
| **Spatial** (space) | Something near a recently used address is likely to be used soon | Reading an array in order |

A common rule of thumb is that 10% of the code is used 90% of the time.

**Why it matters:**

- **Cache** keeps recently used data (temporal) and loads nearby data with it (spatial).
- **Burst mode** relies on spatial locality.
- **Virtual memory and web browsers** use the same idea, keeping recently used items somewhere faster.

**Loops have good locality for instructions:** the same instructions repeat (temporal) and are stored in sequence (spatial).

## Cache-friendly code

Code is **cache friendly** when it has good locality, so more of its accesses hit.

1. **Focus on the inner loops** of the most-used functions, where most time is spent.
2. **Reuse local variables.** The compiler can keep them in registers (temporal locality).
3. **Read data in order, with stride 1** (spatial locality).
4. **Keep the working set small** enough to fit in cache.

**Stride** is the step between one access and the next. When a block is loaded, stride 1 uses every item in it. Larger strides waste more of it.

C stores two-dimensional arrays **row by row**, so the order of the loops matters:

```text
Good: across each row              Poor: down each column
for i in rows                      for j in columns
    for j in columns                   for i in rows
        sum += a[i][j]                     sum += a[i][j]

Stride 1                           Stride = number of columns
Miss, hit, hit, hit, miss ...      Miss, miss, miss, miss ...
```

The hit patterns assume 4 items per block and an array too large for the cache. Both loops give the same answer, but Bryant measured the first as **25 times faster** for large arrays. See [miss rate from stride](equations.md#miss-rate-from-stride).

**Limits:** it helps little when the data already fits in cache or the program is limited by calculation. Some tasks also need scattered access. Heavy tuning can make code harder to read and may suit only one machine.

### Memory mountain

The **memory mountain** is a 3D graph of **read throughput** (data read per second) for different access patterns. Every computer has its own.

| Axis | Shows | Better when |
| --- | --- | --- |
| Working set size | Temporal locality | Smaller, so it fits in a faster cache |
| Stride | Spatial locality | Smaller, so more of each block is used |
| Height | Read throughput | Higher |

```text
Throughput
  high |####  L1
       |    ########  L2
       |            ##########  L3
   low |                      ##########  main memory
       +----------------------------------------> working set size
```

**What it shows** (Core i7 Haswell):

- **Ridges:** throughput drops each time the working set outgrows L1, L2 or L3.
- **Slopes:** throughput falls as stride increases. It levels off once the stride reaches the block size (8 items of 8 bytes = 64 bytes), because every access then needs a new block.
- **Range:** over 14 GB/s at the peak, but only 0.9 GB/s at the lowest point.
- **Spatial locality can rescue large datasets.** In main memory, the best stride is 8 times faster than the worst.
- **Prefetching** loads blocks before they are requested. It keeps stride 1 at about 12 GB/s even when the data is too big for L1 and L2.

**Main lesson:** memory speed is not a single number. It depends on how the program uses memory.

## SRAM vs DRAM

Both are **volatile**: they lose their data without power.

| | SRAM (static) | DRAM (dynamic) |
| --- | --- | --- |
| Stores a bit in | 6 transistors (a **6T** cell) | A tiny capacitor: charged = 1, discharged = 0 |
| Needs refreshing? | No, holds data while powered | Yes, because the charge leaks away within milliseconds |
| Speed | Fast: 1-3 times slower than the CPU | Slow: 5-20 times slower than the CPU |
| Density | Low | High |
| Cost per bit | High | Low |
| Used for | Cache | Main memory |

**Why DRAM is cheaper:** its cells are smaller, so more bits fit on a chip.

**Why use both:** SRAM gives speed and DRAM gives capacity.

A **refresh cycle** tops up DRAM's charge. It adds complexity and takes time that could be used for access.

## DRAM timing

DRAM is arranged as a grid of rows and columns. The address is sent in two halves over the same address lines. This required sequence is the **memory access protocol**.

| Step | What happens |
| --- | --- |
| ROW, or RAS | CPU sends the row address |
| COL, or CAS | CPU sends the column address |
| WAIT | DRAM finds the data. May take several cycles |
| READ, or RD | Data is placed on the data bus |
| IDLE | DRAM recovers before the next access |

**The lecture and Chapter 5 use different timings.** Always use the ones in the question.

```text
Lecture     ROW  COL  WAIT  READ  IDLE               5 cycles
Chapter 5   RAS  CAS  Wait  Wait  RD   Idle  Idle    7 cycles
```

### Access time, latency and cycle time

```text
ROW   COL   WAIT   READ   IDLE
            |--access--|
|-------read latency---|
|----------cycle time--------|
```

| Term | Measured from | Measured to | Lecture example |
| --- | --- | --- | --- |
| **Access time** | Complete address received | Data read | 2 cycles |
| **Read latency** | Start of sending the address | Data read | 4 cycles |
| **Cycle time** | Start of one access | Ready to start the next | 5 cycles |

**Cycle time limits performance most**, because it sets how many separate reads can be made per second. Access time alone makes memory look faster than it is.

**Clock rate is not read rate.** A 1333 MHz DRAM that needs 5 cycles per read makes only about 267 million reads per second.

**Bandwidth** = reads per second × bytes per read. See [memory bandwidth](equations.md#memory-bandwidth).

### Wait states

A **wait state** is a clock cycle the CPU spends waiting for memory. Access time is rounded **up** to whole cycles, so being slightly too slow costs a full extra cycle. **Zero-wait-state** memory responds within one clock cycle.

## Improving memory performance

A single read uses the data bus for only 1 cycle in 5, which is 20% efficiency. These methods spread the cost of the row address, waiting and recovery over several reads.

| Method (4 reads) | Lecture timing | Chapter 5 timing | Best for |
| --- | --- | --- | --- |
| Single reads | 20 cycles, average 5 | 28 cycles, average 7 | Scattered addresses |
| Burst mode | 8 cycles, average 2 | 10 cycles, average 2.5 | Consecutive addresses |
| Fast page mode | 11 cycles, average 2.75 | 13 cycles, average 3.25 | Any order within one row |

### Burst mode

The CPU sends one row and one column address. The DRAM then returns several **consecutive** locations, one per cycle.

```text
ROW  COL  WAIT  READ  READ  READ  READ  IDLE        4 reads in 8 cycles
```

- **Strength:** fastest for sequential code and data.
- **Limit:** a jump to another address ends the burst early, or the extra data read is wasted. The von Neumann shared bus makes this worse, because it switches between instructions and data in different places.
- **In practice:** performance depends on how often bursts can be used. See [mixed access](equations.md#mixed-access-patterns).

### Fast page mode

The CPU sends the row address once, then a new **column** address for each read. A **page** here means one DRAM row.

```text
ROW  COL  WAIT  READ  COL  READ  COL  READ  COL  READ  IDLE        4 reads in 11 cycles
```

- **Strength:** columns can be in any order, so it suits less regular access patterns.
- **Limit:** slower than burst mode because each read needs its own column address. Changing row starts the process again.
- **Long sequences:** the average approaches 2 cycles per read.

### Memory width

A wider bus moves more bytes per read. Going from 8 to 32 bits gives four times the bandwidth.

**Limits:** it does not reduce latency, circuit boards become more complex and expensive, and a very wide read may fetch data that is never used.

## Volatile vs non-volatile memory

| | Volatile | Non-volatile |
| --- | --- | --- |
| Without power | Loses its data | Keeps its data |
| Examples | SRAM, DRAM | ROM, PROM, EPROM, flash |
| Speed | Faster | Slower, especially to write |
| Used for | Running programs and their data | Firmware, settings, long-term storage |

**Effect on design:** a computer needs both. Start-up code must be in non-volatile memory, because main memory is empty at power-on. Programs are then loaded into DRAM to run. Unsaved work in DRAM is lost if the power fails.

**Memory vs storage:** memory is normally a permanent part of the computer and holds data in use. Storage is secondary, non-volatile and often removable. Flash is used for both.

### Types of non-volatile memory

| Type | Programmed | Erased | Best for | Drawback |
| --- | --- | --- | --- | --- |
| **ROM** | During manufacture | Never | Mass-produced or safety-critical devices | High design cost. A change needs a new chip |
| **PROM** | Once, by the customer | Never | Smaller batches | Cannot be corrected |
| **EPROM** | Electrically | UV light | Updates made in person | Cannot be updated remotely |
| **EEROM / EAROM** | Electrically | Electrically | Settings, firmware | Relatively slow |
| **Flash** | Electrically | Electrically | Firmware updates, USB sticks, SSDs | Slower than volatile memory |

Other sources call EEROM "EEPROM".

**Security trade-off:** electrically erasable memory can be updated remotely, but an attacker may also be able to change it. ROM cannot be altered, and EPROM needs physical access.

**Cost trade-off:** ROM chips are cheap to make but expensive to design. With the chapter's figures of $250,000 for design and $5 per chip, 1,000 chips cost $255 each, but 1 million cost $5.25 each.

## Future memory technology

**Limitation:** memory capacity grew because the parts on a chip (the **feature size**) kept shrinking. This is becoming harder.

| Barrier | Why |
| --- | --- |
| **Physics** | Transistors are so small that individual atoms and electrons affect them |
| **Yield** | Yield is the percentage of chips that work. More transistors mean more chance of a fault, so cost rises |
| **Heat and power** | Packing more in raises power density and temperature. This limit is called the **power wall** |

| Development | Benefit | Trade-off |
| --- | --- | --- |
| **Die stacking** | Several chips in one package increase capacity without smaller parts | Heat escapes less easily |
| **Selling part-working chips** | Faulty blocks are disabled, which improves effective yield | Lower capacity |
| **DDR (double data rate)** | Transfers data on both clock edges, increasing bandwidth | Does not remove the initial delay |
| **Memristor** | A new type of component that may lead to new memories | Not yet mature, according to the chapter |

## Physical vs virtual memory

- **Physical memory:** the actual memory chips.
- **Virtual memory:** makes memory appear larger than it is by keeping some data on disk and moving it into physical memory when needed.
- **Trade-off:** larger programs can run, but the system is much slower when it often has to use the disk. See [Week 5](../week_5_memory_management_and_file_systems/content.md#virtual-memory).
