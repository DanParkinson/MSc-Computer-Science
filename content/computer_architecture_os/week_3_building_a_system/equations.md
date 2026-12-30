# Week 3 - Equations

Use **decimal** units for bus rates and disk storage: 1 MB/s = 1,000,000 bytes/s. For conversions, see the [Week 1 units reference](../week_1_discovering_computer_architecture/equations.md#units-reference).

## Quick reference

| Find | Formula |
| --- | --- |
| Raw bandwidth | $\text{clock rate} \times \text{bytes per transfer}$ |
| Cycles per transaction | $\text{overhead} + \text{data transfers}$ |
| Efficiency | $\text{data transfers} / \text{total cycles}$ |
| Real transfer rate | $\text{raw bandwidth} \times \text{efficiency}$ |
| Bandwidth from time | $\text{bytes} / \text{total time}$ |
| Time the bus is held | $\text{total cycles} / \text{clock rate}$ |
| Packet efficiency | $\text{payload} / (\text{payload} + \text{overhead})$ |
| Transmission delay | $\text{packet bits} / \text{raw bit rate}$ |
| Best-case concurrent bandwidth | Sum of the independent bus bandwidths |
| Rotational period | $60 / \text{RPM}$ seconds |
| Average rotational latency | $\text{period} / 2$ |
| Disk transfer rate | $\text{sectors per track} \times \text{bytes per sector} \times \text{RPM} / 60$ |
| Disk read time | $\text{seek} + \text{latency} + \text{transfer time}$ |
| SSD lifetime | $\text{total writes allowed} / \text{writes per day}$ |
| RAID usable capacity | See [RAID capacity](#raid-capacity) |

**Bytes per transfer** = bus width in bits / 8. **Data transfers** = block size in bytes / bytes per transfer.

**Jump to:** [Disk transfer rate](#disk-rotation-and-transfer-rate) · [Disk read time](#disk-read-time) · [SSD lifetime](#ssd-lifetime) · [RAID](#raid-capacity) · [Bus efficiency](#bus-efficiency-and-transfer-rate) · [Bus timing](#synchronous-and-asynchronous-bus-timing) · [USB](#usb-packet-efficiency) · [Network packets](#network-packet-efficiency)

## Disk rotation and transfer rate

$$\text{Rotational period} = \frac{60}{\text{RPM}} \qquad \text{Average latency} = \frac{\text{period}}{2}$$

$$\text{Transfer rate} = \text{sectors per track} \times \text{bytes per sector} \times \text{turns per second}$$

Period is in seconds and turns per second = RPM / 60. The transfer rate is for one head reading continuously.

**A disk spins at 7,200 RPM. Find the worst-case and average rotational latency.** *(Worst case: module quiz)*

$$\text{Worst} = \frac{60}{7200} = 8.33 \text{ ms} \qquad \text{Average} = \frac{8.33}{2} \approx 4.17 \text{ ms}$$

**It has 100 sectors per track, each of 1024 bytes. Find the transfer rate.** *(Chapter 7)*

$$100 \times 1024 \times 120 = 12{,}288{,}000 \text{ bytes/s} \approx 12.3 \text{ MB/s} \approx 11.7 \text{ MiB/s}$$

Chapter 7 gives 11.8 because it rounds the time per byte first.

**Time per sector** = period / sectors per track = 8.33 ms / 100 = 83.3 µs

**Time per byte** = 83.3 µs / 1024 ≈ 81 ns

For the exam version, see the [practice exam answer](example_answers.md#magnetic-disk-essay-practice-exam).

## Disk read time

$$\text{Read time} = \text{seek} + \text{rotational latency} + \frac{\text{bytes read}}{\text{transfer rate}}$$

**A 5,400 RPM drive has a maximum seek of 2 ms, a transfer rate of 100 MB/s and 2 KB sectors. How long does a 3 KB file take to read?** *(Chapter 7)*

A 3 KB file needs 2 whole sectors, so 4 KB is read: 4096 / (100 × 10⁶) ≈ 0.04 ms.

| Case | Seek | Rotation | Transfer | Total |
| --- | --- | --- | --- | --- |
| Worst | 2 ms | 11.1 ms (full turn) | 0.04 ms | **13.14 ms** |
| Best | 0 | 0 | 0.04 ms | **0.04 ms** |
| Average | 1 ms | 5.55 ms (half turn) | 0.04 ms | **6.59 ms** |

$$\text{Average effective rate} = \frac{4096}{6.59 \times 10^{-3}} \approx 0.62 \text{ MB/s}$$

This is far below 100 MB/s, because moving into position takes almost all of the time.

### Two ways to find average access time

**A 7,200 RPM disk has an average seek time of 2 ms.** *(Week 3 review quiz)*

| Method | Working | Average |
| --- | --- | --- |
| **Module quiz** | Worst case = 8.33 + 2 = 10.33 ms, then halve it | **about 5.15 ms** |
| **Standard** | Average seek + half a turn = 2 + 4.17 | **6.17 ms** |

The quiz treats the given seek time as if it were the **maximum**, because it halves it. An average seek time should not normally be halved.

**In the exam:** follow any method given. Otherwise, halve a **maximum** seek time but not an **average** one, and state your assumption.

### Cost of fragmentation

Each separate fragment needs its own seek and rotation:

$$\text{Read time} = \text{fragments} \times (\text{seek} + \text{latency}) + \text{total transfer time}$$

**The same file is split into 2 fragments. Find the worst case.**

$$2 \times (2 + 11.1) + 0.04 = 26.24 \text{ ms}$$

### Sequential vs random access

**A file has 2,500 sectors. Average seek is 4 ms, average latency is 2 ms, and one sector takes 0.008 ms to read.**

- **Random** *(Stallings)*: $2500 \times (4 + 2 + 0.008) = 15{,}020$ ms ≈ **15 s**
- **Sequential:** $4 + 2 + (2500 \times 0.008) = 26$ ms, ignoring moves between tracks

The same data takes almost 600 times longer when it is scattered.

$$\text{Random reads per second} = \frac{1}{6.008 \times 10^{-3}} \approx 166 \text{ IOPS}$$

## Sectors and wasted space

$$\text{Sectors} = \left\lceil \frac{\text{file size}}{\text{sector size}} \right\rceil \qquad \text{Waste} = (\text{sectors} \times \text{sector size}) - \text{file size}$$

The brackets mean round **up**.

| File | 512-byte sectors | Space used | Waste |
| --- | --- | --- | --- |
| 300 bytes | 1 | 512 | 212 bytes |
| 5,000 bytes | 10 | 5,120 | 120 bytes |

**Average waste** is about half a sector per file. For 10,000 files with 4,096-byte sectors: 10,000 × 2,048 ≈ 20.5 MB.

## SSD lifetime

$$\text{Lifetime} = \frac{\text{total writes allowed}}{\text{data written per day}}$$

Write limits are quoted in **TBW** (terabytes written), using decimal units.

**A drive is rated for 300 TBW and the user writes 10 GB a day.** *(Chapter 7)*

$$\frac{300{,}000 \text{ GB}}{10 \text{ GB per day}} = 30{,}000 \text{ days} \approx 82 \text{ years}$$

**With 3,000 TBW** *(lecture)*: 300,000 days ≈ 820 years.

**On a busy server writing 500 GB a day:** 300,000 / 500 = 600 days, which is under 2 years.

This assumes perfect wear-levelling, so the real life may be shorter.

### Cost of a small SSD write

**A 4 KB page is changed in a 512 KB block that must be rewritten.**

$$\frac{512}{4} = 128 \text{ times more data written than requested}$$

This is the worst case. Controllers avoid it by using spare, already erased pages.

## RAID capacity

For $n$ identical disks in total:

| Level | Usable capacity | Six 4 TB disks |
| --- | --- | --- |
| RAID 0 | $n \times \text{size}$ | 24 TB |
| RAID 1 | $n \times \text{size} / 2$ | 12 TB |
| RAID 5 | $(n - 1) \times \text{size}$ | 20 TB |
| RAID 6 | $(n - 2) \times \text{size}$ | 16 TB |

$$\text{Storage efficiency} = \frac{\text{usable capacity}}{\text{total capacity}}$$

RAID 5 here is 20 / 24 = 83% efficient. RAID 1 is always 50% with two copies.

### RAID parity

Parity is the XOR ($\oplus$) of the data. XOR gives 1 when the number of 1s is odd.

**Find the parity of D0 = 1011, D1 = 0110 and D2 = 1100.**

$$P = 1011 \oplus 0110 \oplus 1100 = 0001$$

**The disk holding D1 fails. Rebuild it by XORing everything that is left:**

$$D1 = P \oplus D0 \oplus D2 = 0001 \oplus 1011 \oplus 1100 = 0110$$

**D1 is then changed to 0111. Find the new parity without reading the other disks:**

$$P_{new} = P \oplus D1_{old} \oplus D1_{new} = 0001 \oplus 0110 \oplus 0111 = 0000$$

This is why a small write needs two reads and two writes.

### Chance of losing a RAID array

If each disk has probability $p$ of failing, and failures are independent:

$$\text{RAID 0} = 1 - (1 - p)^n \qquad \text{RAID 1 pair} = p^2$$

**Each disk has a 3% chance of failing in a year:**

- One disk: 3%
- RAID 0 with four disks: $1 - 0.97^4 \approx 11.5\%$
- RAID 1 pair, with no repair: $0.03^2 = 0.09\%$

Real failures may not be independent. Disks of the same age, in the same place, may fail together.

## Bus efficiency and transfer rate

$$\text{Efficiency} = \frac{n}{n + o} \qquad \text{Rate} = \text{raw bandwidth} \times \text{efficiency}$$

| Symbol | Meaning | Units |
| --- | --- | --- |
| $n$ | Data transfers per transaction, one per cycle | Cycles |
| $o$ | Protocol overhead per transaction | Cycles |

**A 32-bit bus runs at 200 MHz with 5 cycles of overhead. Find the rate for single transfers and the efficiency for 16-byte blocks.** *(Module quiz)*

$$\text{Raw bandwidth} = 200 \times 10^6 \times 4 = 800 \text{ MB/s}$$

$$\text{Single transfer rate} = 800 \times \frac{1}{1 + 5} \approx 133 \text{ MB/s}$$

$$n = \frac{16}{4} = 4 \qquad \text{Efficiency} = \frac{4}{4 + 5} \approx 44\%$$

**Common mistake:** using 16 as $n$. Convert bytes to transfers first.

**A 64-bit bus runs at 100 MHz with 4 cycles of overhead. Find the single transfer rate and the efficiency for 32-byte blocks.** *(Module quiz)*

$$\text{Rate} = 100 \times 10^6 \times 8 \times \frac{1}{5} = 160 \text{ MB/s}$$

$$n = \frac{32}{8} = 4 \qquad \text{Efficiency} = \frac{4}{8} = 50\%$$

### PCI example

**PCI: 33 MHz, 32 bits, 5 cycles for arbitration and 1 for turnaround. Find the rate for 1 word and for 10 words.**

$$\text{Raw bandwidth} = 33 \times 10^6 \times 4 = 132 \text{ MB/s}$$

| Words | Cycles | Efficiency | Rate |
| --- | --- | --- | --- |
| 1 | 5 + 1 + 1 = 7 | 14.3% | 18.9 MB/s |
| 10 | 5 + 10 + 1 = 16 | 62.5% | 82.5 MB/s |

**Chapter 6 gives lower figures** (18 and 78) because it uses binary megabytes: 132 million bytes/s is about 126 MiB/s.

### Block size for a target efficiency

$$n = \frac{E \times o}{1 - E}$$

$E$ is the target efficiency as a decimal. Round **up** to a whole transfer.

**How many words give 90% efficiency with 6 cycles of overhead?**

$$n = \frac{0.9 \times 6}{0.1} = 54 \text{ words}$$

### Bus wait time

$$\text{Time held} = \frac{n + o}{\text{clock rate}}$$

**Three other devices each send 64 words on PCI first. How long does a fourth device wait?**

$$\text{Each} = \frac{64 + 6}{33 \times 10^6} \approx 2.12 \text{ µs} \qquad \text{Wait} = 3 \times 2.12 \approx 6.4 \text{ µs}$$

With single-word transactions the wait is only $3 \times 7 / 33 \approx 0.64$ µs, but efficiency falls to 14%.

## Synchronous and asynchronous bus timing

$$\text{Bandwidth} = \frac{\text{bytes transferred}}{\text{total time}}$$

**Both buses are 32 bits wide, and memory takes 125 ns. Which is faster?** *(Module activity)*

**Synchronous, 50 MHz:** one cycle = $1 / (50 \times 10^6) = 20$ ns.

- Send address: 20 ns
- Memory access: 125 ns
- Send data: 20 ns
- Total: 165 ns

$$\frac{4}{165 \times 10^{-9}} \approx 24.24 \text{ MB/s}$$

**Asynchronous, 40 ns per handshake:** four handshakes plus the memory access.

$$(4 \times 40) + 125 = 285 \text{ ns} \qquad \frac{4}{285 \times 10^{-9}} \approx 14.04 \text{ MB/s}$$

**The synchronous bus is about 1.7 times faster.**

**Check the question's rule on rounding.** This one uses 125 ns directly. If memory had to wait for whole cycles, it would take 7 cycles (140 ns).

### Overlapping bus and memory access

When two steps happen at the same time, only the **longer** one counts:

$$\text{Time per block} = \max(\text{memory time}, \text{bus time})$$

**A 64-bit bus runs at 250 MHz. Each transfer takes 1 cycle for the address, 1 for data and 2 idle. Memory takes 100 ns per 32-byte block and overlaps with the bus. Find the bandwidth for 1024 bytes.** *(Module activity)*

1. One cycle = $1 / (250 \times 10^6) = 4$ ns
2. Blocks = 1024 / 32 = 32
3. Transfers per block = 32 / 8 = 4
4. Bus time per block = 4 transfers × 4 cycles × 4 ns = 64 ns
5. Time per block = max(100, 64) = 100 ns
6. Total time = 32 × 100 = 3200 ns

$$\frac{1024}{3200 \times 10^{-9}} = 320 \text{ MB/s}$$

**Memory is the bottleneck,** so a faster bus would not help. Without overlap, each block would take 164 ns and the bandwidth would be about 195 MB/s.

## Bus concurrency: file server

**One shared bus** *(lecture)*: 100 MB/s in total, with the CPU using 50 MB/s.

$$\text{File server capacity} = 100 - 50 = 50 \text{ MB/s}$$

**Two bridged I/O buses:** each has 400 MB/s, with 2 MB/s of control traffic crossing each bridge.

$$\text{File server capacity} = 2 \times (400 - 2) = 796 \text{ MB/s}$$

$$\text{System bus left} = 100 - (2 \times 2) = 96 \text{ MB/s}$$

$$\text{Improvement} = \frac{796}{50} \approx 16 \text{ times}$$

If the CPU still uses 50 MB/s, it has 46 MB/s spare.

**Disks needed to fill one bus,** at 200 MB/s each: 400 / 200 = 2.

**Chapter 6 example:** independent buses of 200, 500 and 1000 MB/s give a best case of 1700 MB/s.

## USB packet efficiency

**USB 1.0 has at least 35 bits of overhead per packet. Find the efficiency for 1 byte and for 1024 bytes.**

$$\text{1 byte} = \frac{8}{8 + 35} = \frac{8}{43} \approx 18.6\%$$

$$\text{1024 bytes} = \frac{8192}{8192 + 35} = \frac{8192}{8227} \approx 99.6\%$$

**Best-case data rate for 1-byte packets at 12 Mbit/s:** $12 \times 0.186 \approx 2.2$ Mbit/s.

**Worst-case bit-stuffing** adds one bit for every 6 payload bits:

$$8192 + \frac{8192}{6} + 35 \approx 9592 \text{ bits} \qquad \text{Efficiency} \approx \frac{8192}{9592} \approx 85.4\%$$

## Network packet efficiency

$$\text{Efficiency} = \frac{\text{payload}}{\text{payload} + \text{overhead}} \qquad \text{Useful rate} = \text{raw rate} \times \text{efficiency}$$

Payload and overhead must use the same unit, either bytes or bits.

**A packet has a 128-byte payload and an 8-byte header.**

$$\frac{128}{128 + 8} = \frac{128}{136} \approx 94\%$$

**Ethernet has 18 bytes of overhead: 14 of header and 4 of CRC.**

| Case | Payload | Packet | Efficiency | Useful rate at 1 Gbit/s |
| --- | --- | --- | --- | --- |
| Worst | 46 bytes | 64 bytes | 71.9% | 719 Mbit/s |
| Best | 1500 bytes | 1518 bytes | 98.8% | 988 Mbit/s |

Chapter 8 rounds the worst case to 72%, giving 720 Mbit/s. It also gives 686, which is the same rate in binary units. Use decimal for network rates.

### Transmission delay

$$\text{Delay} = \frac{\text{packet size in bits}}{\text{raw rate in bits per second}}$$

Use the **whole packet**, including overhead, and multiply bytes by 8.

**Compare payload sizes on a 10 Mbit/s Ethernet network.**

| Payload | Packet | Efficiency | Useful rate | Delay |
| --- | --- | --- | --- | --- |
| 100 bytes | 118 bytes | 84.7% | 8.47 Mbit/s | 94 µs |
| 500 bytes | 518 bytes | 96.5% | 9.65 Mbit/s | 414 µs |
| 1000 bytes | 1018 bytes | 98.2% | 9.82 Mbit/s | 814 µs |
| 1500 bytes | 1518 bytes | 98.8% | 9.88 Mbit/s | 1214 µs |

From 500 to 1500 bytes, speed rises by only 2.4%, but delay almost triples.

### Time to send a file

**Send 1 MB (1,000,000 bytes) over 100 Mbit/s Ethernet with 1500-byte payloads. Ignore gaps and collisions.**

1. Packets = 1,000,000 / 1500 = 666.7, rounded up to 667
2. Overhead = 667 × 18 = 12,006 bytes
3. Total = 1,012,006 × 8 = 8,096,048 bits
4. Time = 8,096,048 / (100 × 10⁶) ≈ **81 ms**

## Peripheral data rates

**Video:** $\text{width} \times \text{height} \times \text{bytes per pixel} \times \text{frames per second}$

**1000 × 800 pixels, 24-bit colour, 50 frames per second:**

$$1000 \times 800 \times 3 \times 50 = 120 \text{ million bytes/s} = 120 \text{ MB/s}$$

**Audio:** $\text{samples per second} \times \text{bytes per sample} \times \text{channels}$

**CD audio, 44,100 samples per second at 16 bits:**

- One channel: 44,100 × 2 = 88,200 bytes/s
- Stereo: 88,200 × 2 = 176,400 bytes/s

Chapter 8 gives about 84 KB/s, which is close to **one** channel.

## Transfers per second

$$\text{Transfers per second} = \frac{1}{\text{clock cycle time} \times \text{cycles per transfer}}$$

**A synchronous bus has a 50 ns clock cycle and makes one transfer per cycle.** *(Module quiz)*

$$\frac{1}{50 \times 10^{-9}} = 20 \text{ million transfers per second}$$

## Address lines

$$\text{Locations} = 2^a$$

Here $a$ is the number of address lines. 10 lines reach 1024 locations, and 1 MB needs 20 lines. See [Week 2](../week_2_making_memories/equations.md#address-lines-and-memory-chips) for more examples.
