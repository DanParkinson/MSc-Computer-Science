# Week 7 - Equations

Formulas marked as practice formulas are not given by the module. The rest come from the module text.

## Contents

- [Chance of at least one failure](#chance-of-at-least-one-failure)
- [Redundant pairs](#redundant-pairs)
- [Two out of three](#two-out-of-three)
- [Availability](#availability)
- [Parity overhead](#parity-overhead)
- [Characters needed to overflow a buffer](#characters-needed-to-overflow-a-buffer)
- [Strength of stack randomisation](#strength-of-stack-randomisation)
- [Time to try every key](#time-to-try-every-key)

## Chance of at least one failure

**Use when:** a system needs every component to work.

$$P(\text{no failures}) = (1 - p)^n$$

$$P(\text{at least one failure}) = 1 - (1 - p)^n$$

| Symbol | Meaning |
| --- | --- |
| $p$ | Chance that one component fails in the period, as a decimal |
| $n$ | Number of components |

This assumes that failures are **independent**, and that each component has the same $p$. If they differ, multiply the individual chances of working.

**Example:** five drives each have a 1% chance of failing.

1. $p = 1\% = 0.01$, so each works with a chance of $0.99$
2. $P(\text{no failures}) = 0.99^5 = 0.951 =$ **95.1%**
3. $P(\text{at least one}) = 1 - 0.951 = 0.049 =$ **4.9%**

**Several specific components all fail:** multiply their chances of failing.

A keyboard and mouse each have a 0.5% chance of failing: $0.005 \times 0.005 = 0.000025 =$ **0.0025%**

**What it shows:** more components make a failure more likely.

## Redundant pairs

**Use when:** each component has a duplicate, and the system fails only if **both** in a pair fail.

$$P(\text{one pair fails}) = p^2$$

$$P(\text{critical failure}) = 1 - (1 - p^2)^m$$

$m$ is the number of **pairs**. $p$ is the chance that one component fails.

**Example:** the five drives become five pairs, so there are 10 drives.

1. One pair fails: $0.01^2 = 0.0001 = 0.01\%$
2. One pair works: $1 - 0.0001 = 0.9999$
3. All five pairs work: $0.9999^5 = 0.9995$
4. Critical failure: $1 - 0.9995 = 0.0005 =$ **0.05%**
5. Any of the 10 drives fails: $1 - 0.99^{10} = 0.096 =$ **9.6%**

**Improvement:** $4.9 \div 0.05 =$ about **98 times** less likely to have a critical failure.

**What it shows:** there are more repairs, but far fewer system failures. This assumes that failed drives are not replaced during the period, so quick repairs make the risk even lower. Shared causes make it higher.

## Two out of three

**Use when:** three units vote and at least two must work, as in triple modular redundancy. This is a practice formula, not one given by the module.

$$P(\text{system fails}) = 3p^2(1 - p) + p^3$$

The first part is the chance that exactly two fail. The second is the chance that all three fail.

**Example:** each processor has a 1% chance of failing.

1. Exactly two fail: $3 \times 0.01^2 \times 0.99 = 0.000297$
2. All three fail: $0.01^3 = 0.000001$
3. System fails: $0.000297 + 0.000001 = 0.000298 =$ **0.0298%**

**What it shows:** the system is about 34 times less likely to fail than one processor ($1 \div 0.0298$). This leaves out faults in the comparison unit.

## Availability

**Use when:** you are given a time between failures and a repair time. This is a practice formula, not one given by the module.

$$\text{Availability} = \frac{\text{MTBF}}{\text{MTBF} + \text{MTTR}}$$

| Symbol | Meaning | Units |
| --- | --- | --- |
| MTBF | Mean time between failures, used here as average working time | hours |
| MTTR | Mean time to repair | hours |

**Example:** MTBF is 50,000 hours. Repairs take 10 hours.

1. Availability = $50{,}000 \div 50{,}010 = 0.9998 =$ **99.98%**
2. Hours in a year = $365 \times 24 = 8{,}760$
3. Expected downtime = $(10 \div 50{,}010) \times 8{,}760 \approx$ **1.75 hours a year**

With a hot-swap repair of 1 hour, downtime falls to about 0.175 hours, or **10.5 minutes** a year.

**What it shows:** faster repair improves availability, even if parts fail just as often.

## Parity overhead

**Use when:** you are asked for the cost of parity bits.

$$\text{Overhead} = \frac{\text{check bits}}{\text{data bits}} \qquad \text{Efficiency} = \frac{\text{data bits}}{\text{total bits}}$$

**Example:** the text HELLO, with **even** parity for each row and column.

```text
        Data       Parity
H       01001000   0
E       01000101   1
L       01001100   1
L       01001100   1
O       01001111   1
Column  01000010   0
```

1. Data bits = $5 \times 8 = 40$
2. Check bits = 5 row + 8 column + 1 corner = $14$
3. Total = $40 + 14 = 54$ bits
4. Overhead = $14 \div 40 =$ **35%** more bits
5. Efficiency = $40 \div 54 =$ **74.1%**

**Compare with row parity only:** 5 check bits, so overhead is $5 \div 40 = 12.5\%$ and efficiency is $40 \div 45 = 88.9\%$.

**Watch out:** 35% more bits does not mean 35% less capacity. The share used for checking is $14 \div 54 = 25.9\%$. The module text calls this a "corresponding reduction", which is easy to misread.

## Characters needed to overflow a buffer

**Use when:** you are given a stack layout and asked what input will corrupt.

$$\text{Bytes written} = n + 1$$

$$\text{Return address is corrupted when } n + 1 > d$$

| Symbol | Meaning | Units |
| --- | --- | --- |
| $n$ | Characters typed | characters (1 byte each) |
| $+1$ | Zero byte that ends the text in C | bytes |
| $d$ | Distance from the start of the buffer to the return address | bytes |

**Example:** `buf` holds 8 bytes. There are 16 unused bytes between it and the return address.

1. Longest safe text: $n + 1 \le 8$, so $n = 7$ **characters**
2. Distance to the return address: $d = 8 + 16 = 24$ bytes
3. Return address corrupted when $n + 1 > 24$, so from $n = 24$ **characters**

**Check with 30 characters:** $30 + 1 = 31$ bytes are written, which fill bytes 0 to 30. The return address is in bytes 24 to 31, so 7 of its 8 bytes are overwritten.

**What it shows:** text of 8 to 23 characters is already a bug, but the program may seem to work.

## Strength of stack randomisation

**Use when:** you are asked how well random stack addresses protect a program.

$$\text{Attempts to cover the range} = \frac{\text{Range of stack addresses}}{\text{Size of nop sled}}$$

| Term | Meaning | Units |
| --- | --- | --- |
| Range of stack addresses | How far the stack position can vary | bytes |
| Size of nop sled | How large a target the attacker has | bytes |

**Example 1: 32-bit and 64-bit systems with a 256-byte sled**

$256 = 2^8$

| System | Range | Attempts |
| --- | --- | --- |
| 32-bit | $2^{23}$ | $2^{23} \div 2^8 = 2^{15} =$ **32,768** |
| 64-bit | $2^{32}$ | $2^{32} \div 2^8 = 2^{24} =$ **16,777,216** |

The 64-bit system needs $2^{24} \div 2^{15} = 2^9 =$ **512 times** as many attempts.

**Example 2: working out the range from addresses**

Addresses run from `0xffffb754` to `0xffffd754`. The sled is 128 bytes.

1. Range = `0xffffd754` - `0xffffb754` = `0x2000` = 8,192 = $2^{13}$ bytes
2. Sled = 128 = $2^7$ bytes
3. Attempts = $2^{13} \div 2^7 = 2^6 =$ **64**

**What it shows:** randomisation makes an attack slower, not impossible. A small range gives very little protection.

## Time to try every key

**Use when:** you are asked to compare the strength of key lengths. This is a practice formula, not one given by the module.

$$\text{Number of keys} = 2^k \qquad \text{Longest time} = \frac{2^k}{r}$$

| Symbol | Meaning | Units |
| --- | --- | --- |
| $k$ | Key length | bits |
| $r$ | Keys tried each second | keys/s |

On average, the key is found in **half** the longest time.

**Example:** an attacker tries $10^{12}$ keys per second.

**64-bit key**

1. Keys = $2^{64} \approx 1.845 \times 10^{19}$
2. Longest time = $1.845 \times 10^{19} \div 10^{12} = 1.845 \times 10^{7}$ s
3. In days = $1.845 \times 10^{7} \div 86{,}400 \approx$ **214 days**
4. Average ≈ **107 days**

**128-bit key**

1. Keys = $2^{128} \approx 3.403 \times 10^{38}$
2. Longest time = $3.403 \times 10^{38} \div 10^{12} = 3.403 \times 10^{26}$ s
3. In years = $3.403 \times 10^{26} \div (365 \times 86{,}400) \approx$ **$1.08 \times 10^{19}$ years**

**What it shows:** doubling the key length does not double the work. Going from 64 to 128 bits multiplies it by $2^{64}$. This applies to shared-key methods such as AES, not to RSA.
