# Formulas

The main formulas on one page. Follow the links for symbols and worked examples.

**Units:** follow the question first. Otherwise use **1024** for memory and data sizes, and **1000** for data rates, disk storage and Hz. 1 byte = 8 bits.

## Processors

[Worked examples](../week_1_discovering_computer_architecture/equations.md)

| Find | Formula |
| --- | --- |
| Frequency | $1 / \text{period}$ |
| CPU time | $\text{instructions} \times CPI / \text{clock rate}$ |
| Average CPI | Sum of (fraction × CPI) |
| MIPS | $\text{clock rate} / (CPI \times 10^6)$ |
| Speedup | $\text{old time} / \text{new time}$ |
| Pipeline clock period | Slowest stage + register delay |
| Pipeline cycles, $n$ instructions, $k$ stages | $k + n - 1 + \text{bubbles}$ |
| Amdahl's Law | $1 / ((1 - P) + P/n)$ |
| Amdahl's maximum | $1 / (1 - P)$ |

## Memory and cache

[Worked examples](../week_2_making_memories/equations.md)

| Find | Formula |
| --- | --- |
| Bandwidth | $(\text{clock rate} / \text{cycles per read}) \times \text{bytes per read}$ |
| AMAT | $(\text{hit rate} \times \text{hit time}) + (\text{miss rate} \times \text{miss time})$ |
| Miss time | Lookup + memory read + any cache fill |
| Percentage reduction | $(\text{old} - \text{new}) / \text{old} \times 100$ |
| Cache sets | $\text{cache size} / (\text{block size} \times \text{lines per set})$ |
| Region end | $\text{start} + \text{size} - 1$ |
| Region size | $\text{end} - \text{start} + 1$ |
| Address lines | $\log_2(\text{locations})$ |
| ECC check bits | Smallest $K$ where $2^K - 1 \geq M + K$, for $M$ data bits |

## Buses, disks and RAID

[Worked examples](../week_3_building_a_system/equations.md)

| Find | Formula |
| --- | --- |
| Raw bandwidth | $\text{clock rate} \times \text{bytes per transfer}$ |
| Bus efficiency | $\text{data cycles} / \text{total cycles}$ |
| Real rate | $\text{raw bandwidth} \times \text{efficiency}$ |
| Rotational period | $60 / \text{RPM}$ seconds |
| Average rotational latency | $\text{period} / 2$ |
| Disk transfer rate | $\text{sectors per track} \times \text{bytes per sector} \times \text{RPM} / 60$ |
| Disk read time | Seek + latency + transfer |
| RAID capacity, $n$ disks | RAID 0: $n$. RAID 1: $n/2$. RAID 5: $n - 1$. RAID 6: $n - 2$. Multiply by disk size |

## Scheduling

[Worked examples](../week_4_operating_system_concepts/equations.md)

$N_a$ = active tasks, $N_y$ = yielding tasks, $t_s$ = useful time, $t_c$ = switching time.

| Find | Formula |
| --- | --- |
| Cycle time $T$ | $N_a(t_s + t_c) + N_y t_c$ |
| One task's CPU share | $t_s / T$ |
| Repeat frequency | $1 / T$, with $T$ in seconds |
| Useful utilisation | $N_a t_s / T$ |

## Memory management and files

[Worked examples](../week_5_memory_management_and_file_systems/equations.md)

| Find | Formula |
| --- | --- |
| Offset bits | $\log_2(\text{page size in bytes})$ |
| Page number | $\text{address} / \text{page size}$, rounded down |
| Offset | $\text{address} \bmod \text{page size}$ |
| Physical address | $(\text{frame} \times \text{page size}) + \text{offset}$ |
| Page table size | $(\text{address space} / \text{page size}) \times \text{entry size}$ |
| Access time with page faults | $(1 - p) \times t_{memory} + p \times t_{fault}$ |
| Pages or sectors needed | $\text{size} / \text{block size}$, rounded up |
| Compression ratio | $\text{original size} / \text{compressed size}$ |

## Networks

[Worked examples](../week_6_computer_networks/equations.md)

| Find | Formula |
| --- | --- |
| Packet efficiency | $\text{payload} / (\text{payload} + \text{overhead})$ |
| Transmission delay | $\text{packet bits} / \text{bits per second}$ |
| Capacity with a bridge | $2B - X$, where $B$ is bandwidth and $X$ is crossing traffic |
| Number of addresses | $2^{\text{bits}}$ |
| Cloud break-even, in months | $\text{purchase cost} / (\text{cloud monthly} - \text{in-house monthly})$ |

## Resilience

[Worked examples](../week_7_security_and_resilience/equations.md)

| Find | Formula |
| --- | --- |
| At least one of $n$ fails | $1 - (1 - p)^n$ |
| Any of $m$ pairs fails | $1 - (1 - p^2)^m$ |
| Availability | $\text{MTBF} / (\text{MTBF} + \text{repair time})$ |
| Parity overhead | $\text{check bits} / \text{data bits}$ |
