# Week 1 - Equations

## Quick reference

| Find | Formula |
| --- | --- |
| Clock period or frequency | $T = 1 / f$ and $f = 1 / T$ |
| Maximum clock rate | $1 / \text{delay of the slowest path}$ |
| CPU time | $IC \times CPI / f$ |
| Average CPI | $\sum (\text{fraction}_i \times CPI_i)$ |
| MIPS | $f / (CPI \times 10^6)$ |
| Program time from MIPS | $IC / (MIPS \times 10^6)$ |
| MIPS per watt | $MIPS / \text{watts}$ |
| Cost per MIPS | $\text{price} / MIPS$ |
| Energy used | $\text{kW} \times \text{hours}$, in kWh |
| Power density | $\text{watts} / \text{volume}$ |
| Total CPU power | $P_{static} + (\text{watts per MHz} \times \text{MHz})$ |
| Average power with sleep | $\sum (\text{fraction of time} \times \text{power})$ |
| Net cycles saved per branch | $(\text{hit rate} \times \text{saving}) - (\text{miss rate} \times \text{penalty})$ |
| Pipeline clock period | $\text{slowest stage} + \text{register delay}$ |
| Pipeline latency | $\text{stages} \times \text{clock period}$ |
| Pipeline throughput | $1 / \text{clock period}$ |
| Cycles for $n$ instructions, $k$ stages | $k + n - 1 + \text{bubbles}$ |
| CPI from instructions per cycle | $1 / \text{instructions per cycle}$ |
| Speedup | $\text{old time} / \text{new time}$ |
| Amdahl's Law: true speedup | $1 / ((1 - P) + P / n)$ |
| Amdahl's Law: maximum speedup | $1 / (1 - P)$ |
| Parallel efficiency | $\text{speedup} / n$ |
| CPI with memory stalls | $\text{base CPI} + \text{misses per instruction} \times \text{penalty in cycles}$ |
| Addressable memory | $2^{\text{address bits}} \times \text{bytes per address}$ |
| Growth by doubling (Moore's law) | $N = N_0 \times 2^{t / d}$ |
| Peak bus bandwidth | $\text{width in bytes} \times \text{transfers per second}$ |

**Symbols:** $f$ = clock rate in Hz, $IC$ = instruction count, $CPI$ = average cycles per instruction.

## Units reference

**Time**

| Unit | Seconds |
| --- | --- |
| 1 ms (millisecond) | $10^{-3}$ |
| 1 µs (microsecond) | $10^{-6}$ |
| 1 ns (nanosecond) | $10^{-9}$ |
| 1 ps (picosecond) | $10^{-12}$ |

**Data size**

| Binary unit | Bytes | Decimal unit | Bytes | Binary is larger by |
| --- | --- | --- | --- | --- |
| KiB (kibibyte) | $2^{10}$ = 1,024 | kB (kilobyte) | $10^3$ | 2.4% |
| MiB (mebibyte) | $2^{20}$ = 1,048,576 | MB (megabyte) | $10^6$ | 4.9% |
| GiB (gibibyte) | $2^{30}$ = 1,073,741,824 | GB (gigabyte) | $10^9$ | 7.4% |
| TiB (tebibyte) | $2^{40}$ | TB (terabyte) | $10^{12}$ | 10.0% |
| PiB (pebibyte) | $2^{50}$ | PB (petabyte) | $10^{15}$ | 12.6% |
| EiB (exbibyte) | $2^{60}$ | EB (exabyte) | $10^{18}$ | 15.3% |
| ZiB (zebibyte) | $2^{70}$ | ZB (zettabyte) | $10^{21}$ | 18.1% |

**Use binary for memory and addressing. Use decimal for data rates and disk storage.** The module's default is binary, and it often writes KB, MB and GB for binary units. The memory calculations below do the same. In an answer, state which you are using.

**Frequency and FLOPS (always decimal)**

| Prefix | Value | Frequency | Floating-point operations per second |
| --- | --- | --- | --- |
| kilo | $10^3$ | kHz | kFLOPS |
| mega | $10^6$ | MHz | MFLOPS |
| giga | $10^9$ | GHz | GFLOPS |
| tera | $10^{12}$ | | TFLOPS |
| peta | $10^{15}$ | | PFLOPS |
| exa | $10^{18}$ | | EFLOPS |
| zetta | $10^{21}$ | | ZFLOPS |
| yotta | $10^{24}$ | | YFLOPS |

## Converting between decimal and binary units

Turn the value into bytes, then divide by 1024 once for KiB, twice for MiB, three times for GiB or four times for TiB.

**Convert 100 million bytes per second to binary megabytes per second.**

$$\frac{100 \times 10^6}{1024^2} \approx 95.4\text{ MiB/s}$$

The module text gives this as 95.3, without rounding up.

**A disk is sold as 1 TB (decimal). How large is it in binary units?**

$$\frac{10^{12}}{1024^3} \approx 931\text{ GiB} \approx 0.91\text{ TiB}$$

## Clock period and frequency

$T$ = clock period in seconds, $f$ = frequency in hertz. The module writes the period as $t$.

**Find the frequency of a clock with a period of 10 ms.**

$$T = 10 \times 10^{-3} = 0.01\text{ s}$$

$$f = \frac{1}{0.01} = 100\text{ Hz}$$

Always convert the period to seconds first.

**Find the period of a 4 GHz clock.**

$$T = \frac{1}{4 \times 10^9} = 0.25 \times 10^{-9}\text{ s} = 0.25\text{ ns}$$

Shortcut: period in ns = 1 / frequency in GHz.

## Gate delay and maximum clock rate

Add the delays of gates **in series**. For **parallel** paths, take the slowest path.

**Each path through a circuit has a 5 ns gate followed by an 8 ns gate. Find the maximum clock rate.**

$$\text{Delay} = 5 + 8 = 13\text{ ns}$$

$$f = \frac{1}{13 \times 10^{-9}} \approx 77 \times 10^6\text{ Hz} = 77\text{ MHz}$$

Adding an identical circuit alongside doubles the gates, but the delay is still 13 ns.

A single 5 ns gate allows $1 / (5 \times 10^{-9})$ Hz = 200 MHz.

## CPU time

**A program runs $2 \times 10^9$ instructions. Compare these CPUs, which share an ISA.**

| CPU | Clock | CPI |
| --- | --- | --- |
| A | 4 GHz | 2.0 |
| B | 3 GHz | 1.2 |

$$\text{Time}_A = \frac{2 \times 10^9 \times 2.0}{4 \times 10^9} = 1.0\text{ s}$$

$$\text{Time}_B = \frac{2 \times 10^9 \times 1.2}{3 \times 10^9} = 0.8\text{ s}$$

$$\text{Speedup} = \frac{1.0}{0.8} = 1.25$$

B is 1.25 times as fast, despite its lower clock rate.

## Average CPI and MIPS

**Find the average CPI and MIPS at 3 GHz.**

| Type | Fraction | CPI | Fraction × CPI |
| --- | --- | --- | --- |
| ALU | 0.5 | 1 | 0.5 |
| Load/store | 0.3 | 4 | 1.2 |
| Branch | 0.2 | 2 | 0.4 |
| **Total** | **1.0** | | **2.1** |

$$MIPS = \frac{3 \times 10^9}{2.1 \times 10^6} \approx 1429$$

Check that the fractions add up to 1. Do not use MIPS to compare different ISAs, because their instructions do different amounts of work.

### Peak MIPS from clock rate and CPI

| CPU | Clock | CPI | Working | Peak MIPS |
| --- | --- | --- | --- | --- |
| X | 3 GHz | 1 | 3000 / 1 | 3000 |
| Y | 5 GHz | 2 | 5000 / 2 | 2500 |
| Z | 5 GHz | 0.8 | 5000 / 0.8 | 6250 |

Shortcut: MIPS = clock in MHz / CPI. Y has a higher clock rate than X but a lower peak MIPS.

### CPI from MIPS and clock rate

Rearrange the same formula: CPI = clock in MHz / MIPS.

| ARM family | Speed | Working | CPI |
| --- | --- | --- | --- |
| ARM2 | 7 MIPS at 12 MHz | 12 / 7 | 1.71 |
| ARM7 | 60 MIPS at 60 MHz | 60 / 60 | 1.0 |
| Cortex | 2000 MIPS at 1 GHz | 1000 / 2000 | 0.5 |

Cortex has a CPI below 1 because it is superscalar: it completes about two instructions per cycle.

### Program time from MIPS

**CPU A runs at 10 MIPS and needs 1000 instructions. CPU B runs at 5 MIPS and needs 800. Which finishes first?**

$$\text{Time}_A = \frac{1000}{10 \times 10^6} = 100\text{ µs} \qquad \text{Time}_B = \frac{800}{5 \times 10^6} = 160\text{ µs}$$

A finishes first, even though it runs more instructions. This assumes both reach their peak MIPS.

## Comparing processors on cost and power

| CPU | MIPS | Power | Size | Price |
| --- | --- | --- | --- | --- |
| A | 10 | 40 W | 20 × 20 × 5 mm | $280 |
| B | 5 | 11 W | 15 × 15 × 5 mm | $150 |
| C | 5 | 15 W | 25 × 25 × 6 mm | $80 |
| D | 8 | 4 W | 25 × 25 × 5 mm | $200 |

**Results** (best in bold)

| CPU | Instructions per hour | MIPS per watt | Watts per MIPS | Price per MIPS | Power density |
| --- | --- | --- | --- | --- | --- |
| A | **36,000 million** | 0.25 | 4 | $28 | 20 mW/mm³ |
| B | 18,000 million | 0.45 | 2.2 | $30 | 9.8 mW/mm³ |
| C | 18,000 million | 0.33 | 3 | **$16** | 4.0 mW/mm³ |
| D | 28,800 million | **2.0** | **0.5** | $25 | **1.3 mW/mm³** |

**Working for CPU A:**

- Instructions per hour: 10 million × 3600 = 36,000 million
- MIPS per watt: 10 / 40 = 0.25
- Watts per MIPS: 40 / 10 = 4
- Price per MIPS: 280 / 10 = $28
- Power density: 40 / (20 × 20 × 5) = 0.02 W/mm³ = 20 mW/mm³

### Cost to buy and run for one year

**Each CPU delivers 1 MIPS all year. Electricity costs $1 per kWh. Which is cheapest overall?**

One year = 365 × 24 = 8760 hours.

$$\text{Total} = \text{price} + \frac{\text{watts per MIPS} \times 8760}{1000} \times \$1$$

| CPU | Energy | Electricity | Price | Total |
| --- | --- | --- | --- | --- |
| A | 35.04 kWh | $35.04 | $280 | $315 |
| B | 19.27 kWh | $19.27 | $150 | $169 |
| C | 26.28 kWh | $26.28 | $80 | **$106** |
| D | 4.38 kWh | $4.38 | $200 | $204 |

C is cheapest over one year, although D is the most power efficient. Over a longer life, D's low running cost matters more. This assumes power scales with MIPS and ignores cooling and the rest of the computer.

**Watts vs watt-hours:** watts measure the rate of using energy. Watt-hours measure the total energy used: watts × hours.

### Battery life

**A battery holds 50 Wh. How long can CPU D run a task that needs 1 MIPS?**

$$\text{Power} = 1 \times 0.5 = 0.5\text{ W} \qquad \text{Time} = \frac{50}{0.5} = 100\text{ hours}$$

## Static and dynamic power

**A CPU has static power of 20 W, dynamic power of 2 W per MHz, a maximum clock of 100 MHz and sleep power of 0.1 W. Compare three ways of running it.**

**Full speed:**

$$P = 20 + (2 \times 100) = 220\text{ W}$$

**Half speed all the time:**

$$P = 20 + (2 \times 50) = 120\text{ W}$$

**Full speed for half the time, asleep for the rest:**

$$P_{average} = (0.5 \times 220) + (0.5 \times 0.1) = 110.05\text{ W}$$

The last two do the same amount of work. Sleeping uses less power here because it also avoids most of the static power. Halving the clock does not halve the total, because the 20 W of static power remains.

This ignores the cost of entering and leaving sleep mode.

## Branch prediction

**Prediction is correct 80% of the time. A correct guess saves 2 cycles and a wrong guess costs 2. Find the net saving per branch.**

$$(0.8 \times 2) - (0.2 \times 2) = 1.6 - 0.4 = 1.2\text{ cycles saved}$$

| Hit rate | Net cycles per branch |
| --- | --- |
| 40% | -0.4 (a loss) |
| 50% | 0 (break-even) |
| 60% | +0.4 |
| 80% | +1.2 |
| 90% | +1.6 |

The break-even point is 50% only because the saving and penalty are equal.

**If 1 in 6 instructions is a branch, how many cycles are saved over 1 million instructions?**

$$\frac{1{,}000{,}000}{6} \times 1.2 = 200{,}000\text{ cycles}$$

## Pipelining

**Shortcut:** throughput in GIPS (billions of instructions per second) = 1000 / clock period in ps.

### Equal stages

**A computation takes 300 ps, plus 20 ps to store the result in a register. Compare it with a pipeline of three 100 ps stages, each with a 20 ps register.**

| | No pipeline | Three stages |
| --- | --- | --- |
| Clock period | 300 + 20 = 320 ps | 100 + 20 = 120 ps |
| Throughput | 1000 / 320 = 3.125 GIPS | 1000 / 120 = 8.33 GIPS |
| Latency | 320 ps | 3 × 120 = 360 ps |

$$\text{Throughput gain} = \frac{8.33}{3.125} \approx 2.67 \qquad \text{Latency increase} = \frac{360}{320} = 1.125$$

The gain is less than 3 because of the register delay.

### Uneven stages

**The stages now take 50, 150 and 100 ps.**

$$\text{Clock period} = 150 + 20 = 170\text{ ps}$$

$$\text{Throughput} = \frac{1000}{170} \approx 5.88\text{ GIPS} \qquad \text{Latency} = 3 \times 170 = 510\text{ ps}$$

The total work is still 300 ps, but the slowest stage sets the clock.

### Choosing where to split

**Blocks A to F take 80, 30, 60, 50, 70 and 10 ps. Registers take 20 ps. Where should one register go to give the highest throughput?**

Make the two halves as even as possible. Splitting after C gives 80 + 30 + 60 = 170 ps and 50 + 70 + 10 = 130 ps.

$$\text{Clock period} = 170 + 20 = 190\text{ ps}$$

$$\text{Throughput} = \frac{1000}{190} \approx 5.26\text{ GIPS} \qquad \text{Latency} = 2 \times 190 = 380\text{ ps}$$

**Best result for more stages:**

| Stages | Split | Clock period | Throughput | Latency |
| --- | --- | --- | --- | --- |
| 3 | AB, CD, EF | 130 ps | 7.69 GIPS | 390 ps |
| 4 | A, BC, D, EF | 110 ps | 9.09 GIPS | 440 ps |
| 5 | A, B, C, D, EF | 100 ps | 10 GIPS | 500 ps |

A sixth stage would not help, because block A alone takes 80 ps.

### Counting cycles

**Run 100 instructions. Without pipelining each takes 6 cycles. The pipeline has 5 stages and no hazards.**

$$\text{Without} = 100 \times 6 = 600\text{ cycles}$$

$$\text{With} = 5 + 100 - 1 = 104\text{ cycles} \qquad CPI = \frac{104}{100} = 1.04$$

$$\text{Speedup} = \frac{600}{104} \approx 5.8\text{, at the same clock rate}$$

### Cost of a data hazard

**A 5-stage pipeline runs ADD, SUB, MUL, MUL. The SUB needs the ADD's result, which costs 2 bubbles. The MULs are independent. Find the CPI, then the CPI if the MULs are moved between the ADD and SUB.**

$$\text{With bubbles} = 5 + 4 - 1 + 2 = 10\text{ cycles} \qquad CPI = \frac{10}{4} = 2.5$$

$$\text{Reordered} = 5 + 4 - 1 = 8\text{ cycles} \qquad CPI = \frac{8}{4} = 2$$

**Bubbles raise CPI, which is worse.** CPI is well above 1 here because the program is so short that filling the pipeline takes up much of the time.

## Amdahl's Law

$$\text{Maximum speedup} = \frac{1}{1 - P} \qquad \text{True speedup} = \frac{1}{(1 - P) + \frac{P}{n}}$$

$P$ = proportion of the work that can be optimised, as a decimal. $n$ = how many times faster that part becomes, e.g. the number of processors.

**Which one?** Use maximum speedup for "best possible" or "upper limit". Use true speedup when the question gives a number of processors or an improvement factor.

### Speedup from parallel processing

**20% of a workload cannot run in parallel and 80% can. Find the speedup on 2, 4 and 1000 processors, and the maximum.**

$$P = 0.8 \qquad 1 - P = 0.2$$

| Processors | Working | True speedup | Efficiency (speedup / $n$) |
| --- | --- | --- | --- |
| 1 | 1 / (0.2 + 0.8) | 1 | 100% |
| 2 | 1 / (0.2 + 0.4) | 1.67 | 83% |
| 4 | 1 / (0.2 + 0.2) | 2.5 | 63% |
| 1000 | 1 / (0.2 + 0.0008) | 4.98 | 0.5% |

$$\text{Maximum speedup} = \frac{1}{0.2} = 5$$

**If the original run time was 100 s, the time on 4 processors is** 100 / 2.5 = 40 s. Check: 20 s that cannot be improved, plus 80 / 4 = 20 s.

### Speedup from another optimisation

**A program spends 40% of its time on floating-point work. A new unit makes that part 10 times faster. Find the overall speedup.**

$$\frac{1}{(1 - 0.4) + \frac{0.4}{10}} = \frac{1}{0.6 + 0.04} = \frac{1}{0.64} \approx 1.56$$

A part made 10 times faster gives only 1.56 times overall, because 60% of the time is unchanged.

### Find the proportion needed

**What proportion must be parallel to run 3 times as fast on 8 processors?**

$$\frac{1}{3} = (1 - P) + \frac{P}{8} \quad\Rightarrow\quad \frac{2}{3} = \frac{7}{8}P \quad\Rightarrow\quad P \approx 0.76$$

About 76% of the work must run in parallel.

**Common mistakes:**

- Using the serial part as $P$. If the question gives the part that *cannot* be improved, subtract it from 1.
- Giving the bottom of the fraction as the answer. For 4 processors, 0.4 is the new time as a share of the old one. The speedup is 1 / 0.4 = 2.5.

## Memory stalls

**A 3 GHz CPU has a base CPI of 1. Each instruction causes 0.01 cache misses on average, and each miss costs 100 ns. What does doubling the clock rate achieve?**

At 3 GHz:

$$\text{Penalty} = 100 \times 10^{-9} \times 3 \times 10^9 = 300\text{ cycles}$$

$$CPI = 1 + 0.01 \times 300 = 4$$

$$\text{Time per instruction} = \frac{4}{3 \times 10^9} \approx 1.333\text{ ns}$$

At 6 GHz, memory still takes 100 ns:

$$\text{Penalty} = 100 \times 10^{-9} \times 6 \times 10^9 = 600\text{ cycles}$$

$$CPI = 1 + 0.01 \times 600 = 7$$

$$\text{Time per instruction} = \frac{7}{6 \times 10^9} \approx 1.167\text{ ns}$$

$$\text{Speedup} = \frac{1.333}{1.167} \approx 1.14$$

Doubling the clock rate makes the CPU only 1.14 times as fast, because most of the time is spent waiting for memory.

## Addressable memory

**How much memory can a 32-bit address reach, with one byte per address?**

$$2^{32} = 2^2 \times 2^{30}\text{ bytes} = 4\text{ GB}$$

**How many address bits does 64 KB need?**

$$64\text{ KB} = 2^6 \times 2^{10} = 2^{16}\text{ bytes} \rightarrow 16\text{ bits}$$

## Bus bandwidth

**A 64-bit bus makes 100 million transfers per second. Find its peak bandwidth.**

$$\frac{64}{8} \times 100 \times 10^6 = 800 \times 10^6\text{ bytes/s} = 800\text{ million bytes per second}$$

Divide by 8 to turn bits into bytes. Real throughput is lower than the peak.

## Binary, decimal and hexadecimal

Hexadecimal is base 16. Each digit stands for exactly 4 bits, so it is a shorter and less error-prone way to write binary.

| Hex | Decimal | Binary | Hex | Decimal | Binary |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0000 | 8 | 8 | 1000 |
| 1 | 1 | 0001 | 9 | 9 | 1001 |
| 2 | 2 | 0010 | A | 10 | 1010 |
| 3 | 3 | 0011 | B | 11 | 1011 |
| 4 | 4 | 0100 | C | 12 | 1100 |
| 5 | 5 | 0101 | D | 13 | 1101 |
| 6 | 6 | 0110 | E | 14 | 1110 |
| 7 | 7 | 0111 | F | 15 | 1111 |

**Convert 10110110 to decimal.**

| 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | 1 | 1 | 0 | 1 | 1 | 0 |

$$128 + 32 + 16 + 4 + 2 = 182$$

**To hexadecimal:** split into groups of 4 bits from the right, then use the table. 1011 = B and 0110 = 6, so the answer is B6.

**Hexadecimal to decimal:** each place is worth 16 times the one to its right. B6 = (11 × 16) + 6 = 182.

**Hexadecimal to binary:** replace each digit with its 4 bits. B6 = 1011 0110.

**Decimal to binary:** divide by 2 repeatedly and read the remainders from last to first.
