# Week 6 - Equations

Packet efficiency and transmission delay are in [Week 3](../week_3_building_a_system/equations.md#network-packet-efficiency).

**Units:** network rates are decimal. Check whether the question uses Mbit/s (megabits) or MB/s (megabytes). 1 byte = 8 bits.

## Contents

- [Capacity with a bridge](#capacity-with-a-bridge)
- [Load on each segment](#load-on-each-segment)
- [Capacity with a switch](#capacity-with-a-switch)
- [Number of addresses](#number-of-addresses)
- [IPv4 address and hexadecimal](#ipv4-address-and-hexadecimal)
- [Servers needed for a load](#servers-needed-for-a-load)
- [Cloud break-even point](#cloud-break-even-point)
- [Remote processing time](#remote-processing-time)
- [How many virtual machines fit](#how-many-virtual-machines-fit)

## Capacity with a bridge

**Use when:** a network is split into two equal segments and some traffic crosses between them.

$$C = 2B - X$$

| Symbol | Meaning | Unit |
| --- | --- | --- |
| $C$ | Total network capacity | Mbit/s or MB/s |
| $B$ | Bandwidth of each segment | same |
| $X$ | Traffic crossing the bridge | same |

**Why subtract $X$?** Data that crosses uses bandwidth on both segments, but is only one piece of traffic.

**Example:** two 100 MB/s segments, with 10 MB/s crossing.

1. Left on each segment: 100 - 10 = 90 MB/s
2. Total: 90 + 90 + 10 = **190 MB/s**
3. Check: (2 × 100) - 10 = 190 MB/s
4. Improvement: (190 - 100) / 100 = **90%**

**Effect of crossing traffic:**

| Traffic crossing | Total capacity | Improvement |
| --- | --- | --- |
| 0 | 200 MB/s | 100% |
| 10 MB/s | 190 MB/s | 90% |
| 50 MB/s | 150 MB/s | 50% |
| 100 MB/s | 100 MB/s | 0% |

**What it shows:** a bridge helps most when most traffic stays inside its own segment.

## Load on each segment

**Use when:** you are given the traffic between nodes and must compare one network with two segments.

- **Single network:** add all the flows.
- **Each segment:** add the flows inside it, plus any that cross the bridge.

**Example:** nodes 2237 and 5318 are on segment 1. Nodes 9920 and 9921 are on segment 2.

| Flow | Rate | Uses |
| --- | --- | --- |
| (a) 2237 to 5318 | 10 MB/s | Segment 1 |
| (b) 2237 to 9921 | 1 MB/s | Both |
| (c) 9920 to 9921 | 10 MB/s | Segment 2 |

1. Single network: 10 + 1 + 10 = **21 MB/s**
2. Segment 1: 10 + 1 = **11 MB/s**
3. Segment 2: 1 + 10 = **11 MB/s**
4. Reduction in load: (21 - 11) / 21 = **47.6%**

**Total traffic is still 21 MB/s**, not 22, because flow (b) must be counted only once. The textbook says "(c)" at this point, but means (b).

## Capacity with a switch

**Use when:** there are more than two equal segments. This extends the bridge formula, assuming that each crossing flow uses exactly two segments and that the switch is fast enough.

$$C = nB - X$$

$n$ is the number of segments, and $X$ is the total traffic crossing between segments.

**Example:** four 100 Mbit/s segments with 40 Mbit/s crossing between them.

$$C = (4 \times 100) - 40 = 360 \text{ Mbit/s}$$

## Number of addresses

**Use when:** finding how many values an address or port can have.

$$\text{Number} = 2^{\text{bits}}$$

| Address | Bits | Number |
| --- | --- | --- |
| Port | 16 | $2^{16}$ = 65,536 |
| IPv4 | 32 | $2^{32}$ = 4,294,967,296, or about 4.3 billion |
| MAC | 48 | $2^{48}$, or about 281 trillion |
| IPv6 | 128 | $2^{128}$, or about $3.4 \times 10^{38}$ |

**Why $256^4$ gives the same answer for IPv4:** each of the four parts is 8 bits, and $2^8 = 256$. So $256^4 = 2^{32}$.

**Private ranges:**

- `192.168.X.X`: two free parts, so $256^2$ = **65,536** addresses
- `10.X.X.X`: three free parts, so $256^3$ = **16,777,216** addresses

In practice, a few addresses are reserved and cannot be given to devices.

## IPv4 address and hexadecimal

**Use when:** converting between dotted-decimal and hex. Convert each of the four parts separately into **two** hex digits.

**Example 1:** 128.2.194.242 to hex.

| Decimal | Working | Hex |
| --- | --- | --- |
| 128 | 8 × 16 + 0 | 80 |
| 2 | 0 × 16 + 2 | 02 |
| 194 | 12 × 16 + 2 | C2 |
| 242 | 15 × 16 + 2 | F2 |

Answer: **0x8002C2F2**

**Example 2:** 0x0A010140 to decimal.

- 0A = 10, 01 = 1, 01 = 1, 40 = 4 × 16 = 64
- Answer: **10.1.1.64**

**Remember:** A = 10, B = 11, C = 12, D = 13, E = 14, F = 15.

**Leading zeros (octal):** 046 in base 8 = (4 × 8) + 6 = **38**.

## Servers needed for a load

**Use when:** planning a distributed system. This is a practice formula, not from the module.

$$\text{Servers} = \left\lceil \frac{\text{peak requests per second}}{\text{requests per second for each server}} \right\rceil$$

Add one if the system must cope with a server failing.

**Example:** 900 requests per second at peak, and each server handles 250.

1. 900 / 250 = 3.6, so **4 servers**
2. Load: 900 / (4 × 250) = 90%
3. If one fails: 3 × 250 = 750, which is less than 900
4. With a spare, use **5 servers**. If one fails, 4 × 250 = 1000, which is enough.
5. Normal load with 5: 900 / 1250 = **72%**

## Cloud break-even point

**Use when:** comparing buying a server with renting. This is a practice formula, not from the module.

$$\text{Months} = \frac{\text{purchase cost}}{\text{cloud cost per month} - \text{in-house running cost per month}}$$

**Example:** a server costs £12,000 plus £300 a month to run. Cloud costs £800 a month.

1. Monthly saving from owning: 800 - 300 = £500
2. Break-even: 12,000 / 500 = **24 months**

| After | In-house | Cloud |
| --- | --- | --- |
| 12 months | 12,000 + (12 × 300) = £15,600 | 12 × 800 = £9600 |
| 24 months | 12,000 + (24 × 300) = £19,200 | 24 × 800 = £19,200 |
| 48 months | 12,000 + (48 × 300) = £26,400 | 48 × 800 = £38,400 |

**What it shows:** cloud is cheaper for short periods. Owning may be cheaper for steady use over several years, but the server may need replacing, and staff time must be counted.

## Remote processing time

**Use when:** deciding whether to process data locally or send it to a server.

$$\text{Transfer time} = \frac{\text{file size in bits}}{\text{network rate in bits per second}}$$

**Example:** a 500 MB image over a 100 Mbit/s link.

1. 500 MB × 8 = 4000 Mbit
2. 4000 / 100 = **40 s** each way

**Processing on several CPUs:** a 5-minute (300 s) job on 5 CPUs takes 300 / 5 = **60 s** if all of it can run in parallel.

If only 90% can run in parallel:

1. Speedup = 1 / (0.1 + 0.9 / 5) = 1 / 0.28 = 3.57
2. Time = 300 / 3.57 = **84 s**

| Method | Working | Total |
| --- | --- | --- |
| Local, 1 CPU | Load 40 + process 300 + save 40 | **380 s** |
| Remote, image already in the cloud | Process 84 | **84 s**, plus a small result |

## How many virtual machines fit

**Use when:** finding how many VMs a server can support. The scarcest resource sets the limit. This is a practice formula.

$$\text{VMs} = \min\left(\left\lfloor \frac{\text{available memory}}{\text{memory per VM}} \right\rfloor, \left\lfloor \frac{\text{available cores}}{\text{cores per VM}} \right\rfloor\right)$$

**Example:** a server has 64 GB of memory and 32 cores. The hypervisor needs 4 GB. Each VM needs 6 GB and 2 cores.

1. Memory: (64 - 4) / 6 = 10
2. Cores: 32 / 2 = 16
3. Limit: **10 VMs**, set by memory

**Improve the right part:** adding cores would not help here. Adding memory would.
