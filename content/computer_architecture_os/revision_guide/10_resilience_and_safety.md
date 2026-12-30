# 10. Resilience and Safety

## Key terms

- **Reliability:** fails rarely.
- **Resilience:** copes and recovers when something fails.
- **Safety:** does not cause harm, even when it fails.
- **Availability:** the proportion of time a system can be used.
- **MTBF:** average time between failures. It is **not a guarantee**.

**Detail:** [Reliability and resilience](../week_7_security_and_resilience/content.md#reliability-and-resilience)

## Redundancy

- Duplicate parts let a system continue after one fails.
- **More parts mean more repairs, but far fewer critical failures.**

| Each drive has a 1% chance of failing | Any failure | Critical failure |
| --- | --- | --- |
| 5 single drives | 4.9% | 4.9% |
| 5 pairs | 9.6% | 0.05% |

- **Costs:** money, space and power.
- **Weak point:** the calculation assumes failures are **independent**. Fire, power cuts and shared bugs can affect every copy.
- **Not a backup:** deletion and ransomware affect every copy.

**Detail:** [Redundancy](../week_7_security_and_resilience/content.md#redundancy) · [Calculations](../week_7_security_and_resilience/equations.md#redundant-pairs)

## Safety-critical systems

- **Wrong results can be worse than no results.**
- **Two processors** can detect a disagreement. **Three** can outvote the faulty one and continue.
- **Lock mode:** cores run the same code and compare results. **Split mode:** they do different work for speed.
- **Graceful degradation:** continue with less speed or fewer features.
- **Safe mode:** a state in which the system can wait or stop without causing harm.

**Detail:** [Safety-critical systems](../week_7_security_and_resilience/content.md#safety-critical-systems)

## Data resilience

| Method | Can do | Limit |
| --- | --- | --- |
| **Single parity** | Detect one wrong bit | Misses an even number of errors |
| **Two-way parity** | Detect more, and locate one wrong bit | More extra bits |
| **CRC** | Detect errors | Data must be sent again |
| **ECC** | Correct errors | More memory and circuitry |

**Trade-off:** more check bits mean less room for data. Decide by the harm an undetected error could cause.

**Detail:** [Data resilience](../week_7_security_and_resilience/content.md#data-resilience)

## Uninterruptible power supply (UPS)

- Battery power for a short time after a power cut.
- **It buys time** to save data, shut down safely or start a generator.
- It covers power problems only, and its batteries need testing.

**Detail:** [UPS](../week_7_security_and_resilience/content.md#uninterruptible-power-supply-ups)
