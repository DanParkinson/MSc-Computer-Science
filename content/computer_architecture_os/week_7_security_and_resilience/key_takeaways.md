# Week 7 - Key Takeaways

The short version for quick revision. Follow the links for detail.

## Lesson 1: Threats and Weaknesses

### Module takeaways

- **Security threats:** viruses must run to do damage. They spread through tricked users, software flaws, networks and USB drives, and can steal, corrupt or lock data. [More](content.md#viruses)
- **Virus checkers:** they match data against known signatures, so new and polymorphic viruses can get past them. [More](content.md#virus-checkers)
- **Architectural exploits:** these use hardware behaviour, such as speculative execution, to reveal data that the OS should protect. [More](content.md#architectural-exploits)
- **Firewalls:** they allow or block network traffic using rules. They cannot stop attacks inside allowed traffic. [More](content.md#firewalls)
- **Encryption and validation:** encryption stops others reading data. Validation shows whether it is unchanged and genuine. [More](content.md#encryption-and-validation)
- **gdb:** it pauses a program so you can inspect registers and memory, and find the instruction that caused a fault. [More](content.md#debugging-with-gdb)
- **Memory safety:** C does not check array bounds, so extra data can overwrite the return address. Use safe code, canaries and ASLR. [More](content.md#buffer-overflow)

### Also know

- **Layered security:** each defence misses something, so use several. [More](content.md#layered-security)
- **Role of the OS:** it isolates processes, limits privileges and controls files, but it relies on the hardware being correct. [More](content.md#role-of-the-operating-system)
- **Spectre:** the processor undoes a wrong guess, but traces stay in the cache and can be found by timing. [More](content.md#spectre)
- **DMA attack:** a plugged-in device reads memory without the OS, even if the computer is locked. [More](content.md#dma-attack)
- **Security vs speed:** turning off Hyperthreading or adding encryption improves safety, but costs performance. [More](content.md#why-they-are-hard-to-stop)
- **Denial of service:** it attacks availability. Blocking addresses helps, but attackers can switch. Cloud providers can cope better. [More](content.md#denial-of-service)
- **Virus vs worm:** a virus needs another program. A worm runs and spreads by itself. [More](content.md#virus-vs-worm)
- **SHA is a hash, not encryption:** the original data cannot be recovered from it. [More](content.md#validation-and-hashing)
- **Hidden overflow:** a program can seem to work even when it writes out of bounds. [More](equations.md#characters-needed-to-overflow-a-buffer)

## Lesson 2: The Resilient System

### Module takeaways

- **Data resilience:** parity, CRC and ECC add extra bits so that errors can be detected. ECC can also correct them. [More](content.md#data-resilience)
- **Fault tolerance:** redundant parts let a system continue after one fails. [More](content.md#redundancy)
- **UPS:** battery power gives a system time to save data, shut down safely or switch to another supply. [More](content.md#uninterruptible-power-supply-ups)
- **Safety:** a system should fail without causing harm. It may need to slow down, stop or move to a safe state. [More](content.md#safety-critical-systems)
- **Reliability and resilience:** reliability means failing rarely. Resilience means coping when failure happens. Critical systems need both. [More](content.md#reliability-and-resilience)

### Also know

- **At least one failure:** $1 - (1 - p)^n$. More parts mean more failures. [More](equations.md#chance-of-at-least-one-failure)
- **Redundant pairs:** more repairs, but far fewer critical failures. [More](equations.md#redundant-pairs)
- **MTBF:** an average, not a guarantee. [More](content.md#failure-rates)
- **Independence:** the calculations assume it, but fire, power faults and shared bugs can stop every copy. [More](content.md#limits-of-redundancy)
- **Two or three processors:** two can detect a disagreement. Three can outvote the faulty one and continue. [More](content.md#triple-modular-redundancy)
- **Graceful degradation:** carrying on with reduced speed or features after a fault. [More](content.md#graceful-degradation)
- **Parity limit:** single parity misses an even number of errors. [More](content.md#data-resilience)
- **Redundancy is not a backup:** deletion and ransomware can affect every copy. [More](content.md#limits-of-redundancy)
