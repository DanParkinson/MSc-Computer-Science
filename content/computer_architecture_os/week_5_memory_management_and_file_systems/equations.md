# Week 5 - Equations

The module gives few calculations this week. Most examples here use made-up figures for practice.

## Contents

- [Pages and offset](#pages-and-offset)
- [Translating a paged address](#translating-a-paged-address)
- [Page table size](#page-table-size)
- [Base address](#base-address)
- [Wasted space in the last page](#wasted-space-in-the-last-page)
- [Average access time with a TLB](#average-access-time-with-a-tlb)
- [Average access time with page faults](#average-access-time-with-page-faults)
- [Sectors needed by a file](#sectors-needed-by-a-file)
- [Average wasted space](#average-wasted-space)
- [Largest disk a file system can track](#largest-disk-a-file-system-can-track)
- [Compression ratio and space saved](#compression-ratio-and-space-saved)
- [Run-length encoding](#run-length-encoding)
- [Reading a compressed file](#reading-a-compressed-file)
- [Size of an uncompressed image](#size-of-an-uncompressed-image)

## Pages and offset

**Use when:** splitting an address into a page number and an offset.

$$\text{Offset bits} = \log_2(\text{page size in bytes})$$

$$\text{Page number bits} = \text{address bits} - \text{offset bits}$$

**Example:** 32-bit addresses with 4 KB pages.

1. Page size: 4 KB = 4 × 1024 = 4096 bytes = $2^{12}$
2. Offset: **12 bits**
3. Page number: 32 - 12 = **20 bits**

## Translating a paged address

**Use when:** a question gives a logical address and a page table.

$$\text{Page number} = \left\lfloor \frac{\text{logical address}}{\text{page size}} \right\rfloor$$

$$\text{Offset} = \text{logical address} \bmod \text{page size}$$

$$\text{Physical address} = (\text{frame number} \times \text{page size}) + \text{offset}$$

**Example:** logical address 8300, with 4 KB pages. The page table says that page 2 is in frame 14.

1. Page number: 8300 / 4096 = 2.03, so page **2**
2. Offset: 8300 - (2 × 4096) = 8300 - 8192 = **108**
3. Frame from the page table: **14**
4. Physical address: (14 × 4096) + 108 = 57,344 + 108 = **57,452**

**Check:** the offset must be smaller than the page size, and does not change.

## Page table size

**Use when:** finding how many entries, or how much memory, a page table needs.

$$\text{Entries} = \frac{\text{virtual address space}}{\text{page size}}$$

$$\text{Table size} = \text{entries} \times \text{entry size}$$

**Textbook example:** 2 GB of virtual memory for each process, with 512-byte pages.

1. 2 GB = $2^{31}$ bytes, and 512 bytes = $2^9$ bytes
2. Entries: $2^{31} / 2^9 = 2^{22}$ = **4,194,304**
3. If each entry takes 4 bytes (an assumption): 4,194,304 × 4 = 16,777,216 bytes = **16 MB per process**

**With 4 KB pages:** $2^{31} / 2^{12} = 2^{19}$ = 524,288 entries, or 2 MB. Pages 8 times larger make the table 8 times smaller.

## Base address

**Use when:** a process is loaded as one continuous block, as in partitioning.

$$\text{Physical address} = \text{base address} + \text{logical address}$$

**Example:** a process starts at 40,000 and uses logical address 250. The physical address is 40,000 + 250 = **40,250**.

## Wasted space in the last page

**Use when:** a process does not fill a whole number of pages.

$$\text{Pages} = \left\lceil \frac{\text{process size}}{\text{page size}} \right\rceil$$

$$\text{Waste} = (\text{pages} \times \text{page size}) - \text{process size}$$

**Example:** a 10 KB process with 4 KB pages.

1. 10 / 4 = 2.5, so **3 pages**
2. Waste: (3 × 4) - 10 = **2 KB**

## Average access time with a TLB

**Use when:** comparing address translation with and without a TLB. This ignores the short time taken by the TLB itself.

$$T = h \times t_m + (1 - h) \times 2t_m$$

| Symbol | Meaning | Unit |
| --- | --- | --- |
| $h$ | TLB hit rate, as a decimal | none |
| $t_m$ | Time for one memory access | ns |

**Example:** memory takes 100 ns, and the TLB hit rate is 98%.

1. Hits: 0.98 × 100 = 98 ns
2. Misses: 0.02 × 200 = 4 ns
3. Average: 98 + 4 = **102 ns**

Without a TLB, every access takes 200 ns.

## Average access time with page faults

**Use when:** showing how page faults affect performance.

$$T = (1 - p) \times t_m + p \times t_f$$

| Symbol | Meaning | Unit |
| --- | --- | --- |
| $p$ | Page fault rate, as a decimal | none |
| $t_m$ | Time for one memory access | ns |
| $t_f$ | Time to deal with a page fault | ns |

**Convert first:** 1 ms = 1,000,000 ns.

**Example:** memory takes 100 ns and a page fault takes 8 ms = 8,000,000 ns.

| Page fault rate | Working | Average |
| --- | --- | --- |
| 1 in 100,000 | (0.99999 × 100) + (0.00001 × 8,000,000) = 100 + 80 | **180 ns** |
| 1 in 1000 | (0.999 × 100) + (0.001 × 8,000,000) = 99.9 + 8000 | **8100 ns** |

**What it shows:** even 1 fault in 1000 makes memory about 81 times slower. The fault rate must be extremely low.

**With an SSD** that handles a fault in 0.1 ms = 100,000 ns, 1 fault in 1000 gives 99.9 + 100 = **200 ns**. This is much better, but still twice as slow as RAM alone.

## Sectors needed by a file

**Use when:** finding how much disk space a file really uses.

$$\text{Sectors} = \left\lceil \frac{\text{file size}}{\text{sector size}} \right\rceil$$

$$\text{Waste} = (\text{sectors} \times \text{sector size}) - \text{file size}$$

**Always round up.** Part of a sector still uses the whole sector.

**Example 1:** a 10,000-byte file with 4096-byte sectors.

1. 10,000 / 4096 = 2.44, so **3 sectors**
2. Space used: 3 × 4096 = 12,288 bytes
3. Waste: 12,288 - 10,000 = **2288 bytes**

**Example 2:** a 4097-byte file needs **2 sectors** and wastes 8192 - 4097 = **4095 bytes**.

## Average wasted space

**Use when:** comparing sector sizes for many files.

$$\text{Total waste} \approx \text{number of files} \times \frac{\text{sector size}}{2}$$

**Example:** 10,000 files.

| Sector size | Working | Total waste | Sectors to track for a 1 MiB file |
| --- | --- | --- | --- |
| 512 bytes | 10,000 × 256 | 2.56 MB | 1,048,576 / 512 = 2048 |
| 4096 bytes | 10,000 × 2048 | 20.48 MB | 1,048,576 / 4096 = 256 |

**What it shows:** small sectors waste 8 times less space here, but need 8 times as many entries for the same file.

## Largest disk a file system can track

**Use when:** the number of sectors is limited.

$$\text{Maximum capacity} = \text{maximum sectors} \times \text{sector size}$$

**Example:** 4096-byte sectors.

| Maximum sectors | Capacity |
| --- | --- |
| 65,536 | 268,435,456 bytes = **268 MB** |
| $2^{32}$ (about 4 billion) | 17,592,186,044,416 bytes = **17.6 TB** |

These use decimal units, as for disk storage. In binary units, they are 256 MiB and 16 TiB.

**What it shows:** supporting more sectors allows larger disks without needing very large sectors.

## Compression ratio and space saved

**Use when:** measuring how well a file has been compressed.

$$\text{Compression ratio} = \frac{\text{original size}}{\text{compressed size}}$$

$$\text{Space saved} = \left(1 - \frac{\text{compressed size}}{\text{original size}}\right) \times 100\%$$

| Original | Compressed | Ratio | Space saved |
| --- | --- | --- | --- |
| 10,000 bytes | 8000 bytes | 10,000 / 8000 = **1.25** | 20% |
| 20,000 bytes | 5000 bytes | 20,000 / 5000 = **4** | 75% |

**Check:** a ratio below 1 means the file became larger.

**Size on disk:** files still use whole sectors. With 1024-byte sectors:

- 10,000 bytes: 9.77, so 10 sectors = **10,240 bytes**
- 8000 bytes: 7.81, so 8 sectors = **8192 bytes**

## Run-length encoding

**Use when:** counting the size after RLE. This assumes 1 byte for the count and 1 byte for the value.

$$\text{RLE size} = \text{number of runs} \times 2 \text{ bytes}$$

**Example:** 1 1 1 4 2 8 8 8 8 8 6 5 5 5 5 (15 bytes)

1. Runs: 1 1 1, then 4, then 2, then 8 8 8 8 8, then 6, then 5 5 5 5 = **6 runs**
2. RLE size: 6 × 2 = **12 bytes**
3. Ratio: 15 / 12 = **1.25**

**Worst case:** 15 different values make 15 runs and need 30 bytes, so the ratio is 0.5.

## Reading a compressed file

**Use when:** deciding whether compression makes reading faster or slower.

$$T = t_{seek} + (n \times t_{sector}) + t_{decompress}$$

| Symbol | Meaning | Unit |
| --- | --- | --- |
| $t_{seek}$ | Time to find the file | ms |
| $n$ | Sectors to read | sectors |
| $t_{sector}$ | Time to read one sector | ms |
| $t_{decompress}$ | CPU time to decompress | ms |

**Example:** seek 5 ms, 100 sectors at 0.1 ms each. Compression reduces the file to 60%, and decompression takes 2 ms.

1. Uncompressed: 5 + (100 × 0.1) = **15 ms**
2. Compressed: 5 + (60 × 0.1) + 2 = 5 + 6 + 2 = **13 ms**
3. Time saved: (15 - 13) / 15 = **13.3%**
4. Speed increase: 15 / 13 = 1.154, so **15.4%** faster
5. Compression ratio: 100 / 60 = **1.67**

**Break-even point:** 15 - (5 + 6) = **4 ms**. If decompression takes longer than this, reading becomes slower.

The textbook's "around 15%" is the increase in speed, not the reduction in time. It also shortens the ratio to 1.66.

## Size of an uncompressed image

**Use when:** finding the size of a bitmap (BMP) image, ignoring its small header.

$$\text{Size} = \text{width} \times \text{height} \times \text{bytes per pixel}$$

**Example:** 1920 × 1080 pixels at 3 bytes per pixel = 6,220,800 bytes = **6.2 MB** (5.93 MiB).
