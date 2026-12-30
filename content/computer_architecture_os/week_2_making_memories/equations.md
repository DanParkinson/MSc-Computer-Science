# Week 2 - Equations

For units and conversions, see the [Week 1 units reference](../week_1_discovering_computer_architecture/equations.md#units-reference). Use **decimal** for bandwidth and data rates, and **binary** for memory capacity, unless the question says otherwise.

## Quick reference

| Find | Formula |
| --- | --- |
| Reads per second | $\text{clock rate} / \text{cycles per read}$ |
| Bandwidth | $\text{reads per second} \times \text{bytes per read}$ |
| Average cycles per read | $\text{total cycles} / \text{number of reads}$ |
| Average for mixed access | $\sum (\text{fraction of reads} \times \text{cycles per read})$ |
| Bus efficiency | $\text{reads} / \text{total cycles}$ |
| Time in cycles | $\text{time} \times \text{clock rate}$, rounded up |
| AMAT | $(\text{hit rate} \times \text{hit time}) + (\text{miss rate} \times \text{miss time})$ |
| Miss time | $\text{lookup} + \text{memory read} + \text{any cache fill}$ |
| AMAT, short form | $\text{hit time} + (\text{miss rate} \times \text{miss penalty})$ |
| Percentage reduction | $(\text{old} - \text{new}) / \text{old} \times 100$ |
| Number of sets | $\text{cache size} / (\text{block size} \times \text{lines per set})$ |
| Region end address | $\text{start} + \text{size} - 1$ |
| Address lines | $\log_2(\text{locations})$ |
| Blocks in a cache | $\text{cache size} / \text{block size}$ |
| Accesses reaching main memory | $\text{L1 miss rate} \times \text{L2 miss rate}$ |
| ECC check bits | Smallest $K$ where $2^K - 1 \geq M + K$ |
| Speedup | $\text{old cycles per read} / \text{new cycles per read}$ |

**Bytes per read** = bus width in bits / 8.

**Jump to:** [Memory maps](#memory-map-calculations) · [Address lines](#address-lines-and-memory-chips) · [Error-correcting codes](#error-correcting-codes) · [AMAT](#average-memory-access-time-amat) · [Multilevel cache](#multilevel-cache) · [Address fields](#cache-address-fields) · [Miss rate from stride](#miss-rate-from-stride) · [DRAM cycles](#counting-cycles-for-dram-reads) · [Mixed access](#mixed-access-patterns)

## Memory bandwidth

**A 1333 MHz DRAM needs 5 cycles per read and has a 32-bit bus. Find the read rate and bandwidth.**

$$\text{Reads per second} = \frac{1333 \times 10^6}{5} \approx 266.6 \text{ million}$$

$$\text{Bandwidth} = 266.6 \times 10^6 \times 4 \approx 1066 \text{ million bytes/s}$$

$$\frac{1066 \times 10^6}{1024^2} \approx 1017 \text{ MiB/s} \approx 1 \text{ GB/s}$$

The lecture gets 1064 and 1014 because it rounds the read rate down to 266 first. Round only at the end.

**Common mistakes:** using the clock rate as the read rate, and forgetting to turn bits into bytes.

## Counting cycles for DRAM reads

Write out the sequence and count the cycles. For $n$ reads in a row:

| Method | Lecture timing | Chapter 5 timing |
| --- | --- | --- |
| Sequence for one read | ROW, COL, WAIT, READ, IDLE | RAS, CAS, Wait, Wait, RD, Idle, Idle |
| Single reads | $5n$ | $7n$ |
| Burst mode | $4 + n$ | $6 + n$ |
| Fast page mode | $3 + 2n$ | $5 + 2n$ |

**These formulas work only for these timings.** For any others, count the cycles.

**Four reads:**

| Method | Lecture | Average | Chapter 5 | Average |
| --- | --- | --- | --- | --- |
| Single | 20 | 5 | 28 | 7 |
| Burst | 8 | 2 | 10 | 2.5 |
| Page | 11 | 2.75 | 13 | 3.25 |

## Comparing methods by bandwidth

**Use the lecture timings with a 1333 MHz clock and a 32-bit bus.**

| Method | Cycles per read | Million bytes/s | Binary GB/s |
| --- | --- | --- | --- |
| Single | 5 | 1066 | 1.0 |
| Burst of 4 | 2 | 2666 | 2.5 |
| Page, 4 reads | 2.75 | 1939 | 1.8 |
| Page, very long sequence | Approaches 2 | 2666 | 2.5 |

$$\text{Burst speedup} = \frac{5}{2} = 2.5$$

## Mixed access patterns

**Burst mode is used for 40% of reads at 2.5 cycles each. The rest are single reads at 7 cycles. The bus is 32 bits wide and the clock is 1000 MHz. Find the average data rate.**

$$\text{Average} = (0.4 \times 2.5) + (0.6 \times 7) = 1.0 + 4.2 = 5.2 \text{ cycles per read}$$

$$\text{Bandwidth} = \frac{1000 \times 10^6}{5.2} \times 4 \approx 769 \text{ million bytes/s} \approx 734 \text{ MiB/s}$$

**Check:** the average must lie between 2.5 and 7. It is closer to 7 because most reads are single.

Average the **cycles** first, then find the bandwidth. Averaging the two bandwidths gives the wrong answer.

## Effect of bus width

**A 1000 MHz memory needs 5 cycles per read. Compare 8-bit and 32-bit buses.**

$$\frac{1000 \times 10^6}{5} = 200 \text{ million reads/s}$$

| Bus width | Bytes per read | Bandwidth |
| --- | --- | --- |
| 8 bits | 1 | 200 million bytes/s |
| 32 bits | 4 | 800 million bytes/s |

## Wait states

**A 2 GHz CPU uses memory with a 1.2 ns access time. How many wait states are needed?**

$$\text{Clock period} = \frac{1}{2 \times 10^9} = 0.5 \text{ ns}$$

$$\frac{1.2}{0.5} = 2.4 \rightarrow 3 \text{ cycles}$$

The first cycle is not a wait, so there are **2 wait states**. Always round up, because the CPU cannot use part of a cycle.

## Read time from RAS, CAS and access time

**Access time is 3 cycles, RAS and CAS take 1 cycle each, and there is no recovery time. Find the average read time.** *(Module quiz)*

$$1 + 1 + 3 + 0 = 5 \text{ cycles}$$

## Data transfer rate in bits

**A memory takes 5 cycles per read at 1 GHz and is 16 bits wide. Find the data transfer rate.** *(Module quiz)*

$$\frac{1 \times 10^9}{5} \times 16 = 3.2 \times 10^9 \text{ bits/s} = 3.2 \text{ Gbps}$$

In bytes: $3.2 / 8 = 0.4$ GB/s. Small **b** means bits and capital **B** means bytes.

## Average memory access time (AMAT)

$$\text{AMAT} = (h \times t_{hit}) + (m \times t_{miss})$$

| Symbol | Meaning | Units |
| --- | --- | --- |
| $h$ | Hit rate, as a decimal | None |
| $m$ | Miss rate, $1 - h$ | None |
| $t_{hit}$ | Time for a hit | Cycles or ns |
| $t_{miss}$ | **Total** time for a miss: lookup + memory read + any cache fill | Cycles or ns |

**The same formula in a shorter form:**

$$\text{AMAT} = t_{hit} + (m \times \text{miss penalty})$$

Here the **miss penalty** is only the extra time after the lookup. Do not add the lookup twice.

**The cache takes 2 cycles, memory takes 5 and the hit rate is 90%.** *(Lecture)*

$$t_{miss} = 2 + 5 = 7 \text{ cycles}$$

$$\text{AMAT} = (0.9 \times 2) + (0.1 \times 7) = 1.8 + 0.7 = 2.5 \text{ cycles}$$

**Check with the short form:** $2 + (0.1 \times 5) = 2.5$

**Chapter 5 version:** 3-cycle SRAM and 5-cycle DRAM give $(0.9 \times 3) + (0.1 \times 8) = 3.5$ cycles.

For a question with a cache fill, see the [practice exam answer](example_answers.md#cache-and-amat-essay-practice-exam).

### Percentage reduction and speedup

**AMAT falls from 2.64 to 2.32 cycles.**

$$\text{Reduction} = \frac{2.64 - 2.32}{2.64} \times 100 \approx 12.1\%$$

$$\text{Speedup} = \frac{2.64}{2.32} \approx 1.14$$

Divide by the **original** AMAT for the reduction.

**Effect on the whole program:** if memory access is 40% of run time, a 12.1% reduction saves only $0.4 \times 12.1 \approx 4.8\%$ of the total.

### Hit rate needed for a target AMAT

$$m = \frac{\text{target AMAT} - t_{hit}}{\text{miss penalty}}$$

**The hit time is 2 cycles and the miss penalty is 5. What hit rate gives an AMAT of 2.25 cycles?**

$$m = \frac{2.25 - 2}{5} = 0.05 \quad\Rightarrow\quad h = 95\%$$

### Break-even hit rate

A cache only helps if AMAT is lower than reading main memory directly. **With a 2-cycle cache and 5-cycle memory:**

$$2 + 5m < 5 \quad\Rightarrow\quad m < 0.6$$

The hit rate must be **above 40%**.

## Multilevel cache

Work from the level **furthest** from the CPU inwards. The average time of one level becomes the miss penalty of the level above.

$$\text{AMAT}_{L2} = t_{L2} + (m_{L2} \times t_{memory})$$

$$\text{AMAT}_{total} = t_{L1} + (m_{L1} \times \text{AMAT}_{L2})$$

**On-chip cache: 1 cycle, 80% hits. External cache: 2 cycles, 90% hits. Main memory: 5 cycles.** *(Lecture)*

**Step 1, external cache and memory:**

$$(0.9 \times 2) + (0.1 \times 7) = 2.5 \text{ cycles}$$

**Step 2, add the on-chip cache:**

$$(0.8 \times 1) + (0.2 \times (1 + 2.5)) = 0.8 + 0.7 = 1.5 \text{ cycles}$$

**Speedup over main memory alone:** $5 / 1.5 \approx 3.3$

**Accesses that reach main memory:** $0.2 \times 0.1 = 0.02 = 2\%$

The L2 hit rate here counts only the requests that miss in L1.

**Chapter 5 version:** L1 takes 1 cycle with 90% hits, and the external average is 3.5. This gives $(0.9 \times 1) + (0.1 \times 4.5) = 1.35$ cycles.

## Split cache

**Each cache averages 1.35 cycles per read, and both can be read at once. The clock is 1000 MHz.**

$$\text{Average per access} = \frac{1.35}{2} \approx 0.68 \text{ cycles}$$

$$\text{Each cache} = \frac{1000}{1.35} \approx 741 \text{ million reads/s}$$

$$\text{Both together} \approx 1481 \text{ million reads/s}$$

**Chance that both miss together,** at 10% each: $0.1 \times 0.1 = 0.01 = 1\%$. This assumes the misses are independent.

**Chapter 5 differs:** it gives about 1470 million reads/s for instructions **and** the same for data. The 0.68 figure already counts both caches, so 1470 should be the combined total.

## Cost of a memory system

$$\text{Cost} = (\text{SRAM size} \times \text{SRAM price}) + (\text{DRAM size} \times \text{DRAM price})$$

**SRAM costs $200 per GB and DRAM costs $50 per GB. Cost 512 MB of cache with 4 GB of DRAM.**

- SRAM: 0.5 GB × 200 = 100
- DRAM: 4 GB × 50 = 200
- **Total: 300 dollars**

This costs 50% more than DRAM alone (200 dollars), but reduces the average read from 5 to 3.5 cycles, which is 30% less.

## Cache address fields

$$\text{Lines} = \frac{\text{cache size}}{\text{block size}} \qquad \text{Sets} = \frac{\text{cache size}}{\text{block size} \times \text{lines per set}}$$

| Field | Bits |
| --- | --- |
| Position within the block | $\log_2(\text{block size})$ |
| Set | $\log_2(\text{number of sets})$ |
| Tag | Address bits - set bits - position bits |

Measure the block in **words** if each address names a word, or in **bytes** if each address names a byte.

**A 32 KB, 8-way cache has 64-byte blocks and 32-bit byte addresses. Find the fields.**

$$\text{Sets} = \frac{32 \times 1024}{64 \times 8} = 64$$

- Position: $\log_2 64 = 6$ bits
- Set: $\log_2 64 = 6$ bits
- Tag: $32 - 6 - 6 = 20$ bits

### Tag storage

**Compare a tag for every word with a tag for every 16-word block. Words and addresses are 32 bits, each address names one word, and the cache is fully associative.** *(Chapter 5)*

| | One word per tag | 16 words per tag |
| --- | --- | --- |
| Data | 32 bits | 16 × 32 = 512 bits |
| Tag | 32 bits | 32 - 4 = 28 bits |
| Total | 64 bits | 540 bits |
| **Per word** | **64 bits** | **540 / 16 = 33.75 bits** |

Adding a valid and dirty bit for **each word** gives $540 + 32 = 572$ bits, or 35.75 per word.

## Miss rate from stride

$$\text{Miss rate} = \min\left(1, \frac{\text{item size} \times \text{stride}}{\text{block size}}\right)$$

Use it for reading a large array in order, starting with an empty cache and no prefetching.

**Items are 4 bytes and blocks are 16 bytes:**

| Stride | Working | Miss rate |
| --- | --- | --- |
| 1 | 4 / 16 | 25% |
| 2 | 8 / 16 | 50% |
| 4 | 16 / 16 | 100% |
| 8 | 32 / 16, limited to 1 | 100% |

## Memory map calculations

$$\text{End} = \text{start} + \text{size} - 1 \qquad \text{Next start} = \text{end} + 1 \qquad \text{Size} = \text{end} - \text{start} + 1$$

Sizes are in **bytes** here (one byte per address) and use binary units.

| Size | Hexadecimal | Size | Hexadecimal |
| --- | --- | --- | --- |
| 1 KB | 400 | 32 KB | 8000 |
| 2 KB | 800 | 64 KB | 10000 |
| 4 KB | 1000 | 128 KB | 20000 |
| 8 KB | 2000 | 512 KB | 80000 |
| 16 KB | 4000 | 1 MB | 100000 |

**Place 4 KB of ROM at 0000h, followed by 32 KB of DRAM.**

- ROM end: 0000 + 1000 - 1 = **0FFFh**
- DRAM start: 0FFF + 1 = **1000h**
- DRAM end: 1000 + 8000 - 1 = **8FFFh**

**How large is the region 9000h to EFFFh?**

$$\text{EFFF} - 9000 + 1 = 6000_{16} = 24 \text{ KB}$$

**Final checks:**

1. Each region starts one after the previous end, so there are no gaps or overlaps.
2. The last address is total size - 1. For 128 KB, this is 0x0001FFFF.
3. All sizes, including unused space, add up to the total.

For a full example, see the [practice exam answer](example_answers.md#memory-map-essay-practice-exam).

### Checking alignment

An address is aligned to $n$ bytes if address / $n$ has no remainder. For 4 bytes, the last hexadecimal digit must be 0, 4, 8 or C.

- 0x00010004: ends in 4, so it is aligned.
- 0x00010006: ends in 6, so it is **not** aligned.

**How many 32-bit registers fit in 8 KB?** $8192 / 4 = 2048$

If the region starts at 0x00010000, the last register starts at $\text{0x00010000} + 8192 - 4 = \text{0x00011FFC}$.

## Address lines and memory chips

$$\text{Locations} = 2^{\text{address lines}} \qquad \text{Address lines} = \log_2(\text{locations})$$

| Address lines | Memory, one byte per address |
| --- | --- |
| 16 | 64 KB |
| 20 | 1 MB |
| 32 | 4 GB |

**A module has four 8K × 8 chips. How many address lines reach all of it?** *(Module quiz)*

"8K × 8" means 8K locations of 8 bits each.

$$4 \times 8\text{K} = 32\text{K} = 2^{15} \rightarrow 15 \text{ lines}$$

13 lines choose the location inside a chip, and 2 choose the chip. This assumes the chips add **capacity**. If all four were read together to make a 32-bit word, only 13 would be needed.

## Error-correcting codes

For $M$ data bits, single-error correction needs the smallest $K$ that satisfies:

$$2^K - 1 \geq M + K$$

SEC-DED needs one more bit than this.

$$\text{Overhead} = \frac{\text{check bits}}{\text{data bits}} \times 100$$

**How many check bits does an 8-bit word need?**

- $K = 3$: $2^3 - 1 = 7$, which is less than $8 + 3 = 11$. Not enough.
- $K = 4$: $2^4 - 1 = 15$, which is at least $8 + 4 = 12$. **Enough.**

| Data bits | SEC check bits | Overhead | SEC-DED check bits | Overhead |
| --- | --- | --- | --- | --- |
| 8 | 4 | 50% | 5 | 62.5% |
| 16 | 5 | 31.25% | 6 | 37.5% |
| 32 | 6 | 18.75% | 7 | 21.88% |
| 64 | 7 | 10.94% | 8 | 12.5% |
| 128 | 8 | 6.25% | 9 | 7.03% |
| 256 | 9 | 3.52% | 10 | 3.91% |

### Hamming code

Check bits go in positions that are powers of 2. Data bits fill the rest.

| Position | 12 | 11 | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bit | D8 | D7 | D6 | D5 | **C8** | D4 | D3 | D2 | **C4** | D1 | **C2** | **C1** |

Each check bit is the XOR of these data bits ($\oplus$ means XOR: the result is 1 if the number of 1s is odd):

- $C1 = D1 \oplus D2 \oplus D4 \oplus D5 \oplus D7$
- $C2 = D1 \oplus D3 \oplus D4 \oplus D6 \oplus D7$
- $C4 = D2 \oplus D3 \oplus D4 \oplus D8$
- $C8 = D5 \oplus D6 \oplus D7 \oplus D8$

**Store 00111001 (D8 to D1), then find the error when D3 changes from 0 to 1.** *(Stallings)*

**Step 1, check bits when writing:**

- $C1 = 1 \oplus 0 \oplus 1 \oplus 1 \oplus 0 = 1$
- $C2 = 1 \oplus 0 \oplus 1 \oplus 1 \oplus 0 = 1$
- $C4 = 0 \oplus 0 \oplus 1 \oplus 0 = 1$
- $C8 = 1 \oplus 1 \oplus 0 \oplus 0 = 0$

Stored check bits (C8 C4 C2 C1) = **0111**. The full stored word is 001101001111.

**Step 2, check bits when reading the changed data:** with D3 = 1, C2 and C4 change, giving **0001**.

**Step 3, compare them:**

$$0111 \oplus 0001 = 0110_2 = 6$$

The error is in **position 6**, which is D3. Change it back to 0.

| Syndrome | Meaning |
| --- | --- |
| All 0s | No error detected |
| Exactly one 1 | A check bit is wrong. The data is fine |
| More than one 1 | The number gives the position of the wrong data bit |

## Chip yield

$$\text{Yield} = \frac{\text{working chips}}{\text{chips made}} \qquad \text{Cost per working chip} = \frac{\text{cost to make one chip}}{\text{yield}}$$

**Each chip costs $7 to make and the yield is 70%.**

$$\frac{7}{0.7} = 10 \text{ dollars per working chip}$$
