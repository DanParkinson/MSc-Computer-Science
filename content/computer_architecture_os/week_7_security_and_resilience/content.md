# Week 7 - Security and Resilience

**Other files:** [Key takeaways](key_takeaways.md) · [Equations](equations.md) · [Example answers](example_answers.md) · [Quiz](quiz.md) · [Practice exam](../practice_exam.md)

## Contents

**Resilience**

- **[Reliability and resilience](#reliability-and-resilience)**: [Failure rates](#failure-rates)
- **[Redundancy](#redundancy)**: [Limits](#limits-of-redundancy)
- **[Safety-critical systems](#safety-critical-systems)**: [Triple modular redundancy](#triple-modular-redundancy) · [Lock and split mode](#lock-mode-and-split-mode) · [Graceful degradation](#graceful-degradation)
- **[Data resilience](#data-resilience)**
- **[Uninterruptible power supply (UPS)](#uninterruptible-power-supply-ups)**

**Security**

- **[Layered security](#layered-security)**: [Choosing defences](#choosing-defences) · [Role of the operating system](#role-of-the-operating-system)
- **[Security threats](#security-threats)**: [Denial of service](#denial-of-service)
- **[Viruses](#viruses)**: [Virus vs worm](#virus-vs-worm) · [Virus examples](#virus-examples) · [Virus checkers](#virus-checkers)
- **[Architectural exploits](#architectural-exploits)**: [Spectre](#spectre) · [TLBleed](#tlbleed) · [DMA attack](#dma-attack) · [Why they are hard to stop](#why-they-are-hard-to-stop)
- **[Firewalls](#firewalls)**
- **[Encryption and validation](#encryption-and-validation)**: [Encryption](#encryption) · [Validation and hashing](#validation-and-hashing)
- **[Buffer overflow](#buffer-overflow)**: [How the stack is corrupted](#how-the-stack-is-corrupted) · [Defences](#defences-against-buffer-overflow)
- **[Debugging with gdb](#debugging-with-gdb)**: [Tracing a buffer overflow](#tracing-a-buffer-overflow)

## Reliability and resilience

| Term | Meaning | Question it answers |
| --- | --- | --- |
| **Reliability** | How likely the system is to work without failing | How often does it fail? |
| **Resilience** | How well the system continues, adapts and recovers when something goes wrong | What happens when it fails? |
| **Fault tolerance** | Continuing to work correctly even though a part has failed | Can it carry on? |
| **Availability** | The proportion of time the system is usable | How often can I use it? |
| **Safety** | Avoiding harm to people, even during a failure | Who could be hurt? |

**Why the difference matters:** every component fails eventually. A reliable system with no backup may rarely fail, but stop completely when it does. A resilient system expects failure and plans for it.

**Reliable is not the same as safe.** A system can keep running and still give dangerous results. A safe system may need to stop.

### Failure rates

- **Mean time between failures (MTBF)** is the average time between failures. It is an **average, not a guarantee**. A drive with an MTBF of 50,000 hours could fail much sooner or later.
- **Independent failure rate** is the chance that any one component fails.
- **Critical failure** is one that stops the whole system.
- **More components mean more failures.** Without redundancy, a system that needs every part to work is less reliable than any single part.

See [chance of at least one failure](equations.md#chance-of-at-least-one-failure).

## Redundancy

**Redundancy** means having more than one component able to do the same job. If one fails, another continues.

| Benefit | Cost or limit |
| --- | --- |
| The system survives a failure | More equipment to buy |
| Repairs can be made without stopping it | More space, power and heat |
| A critical failure is much less likely | **More individual failures**, because there are more parts |

**Example:** five drives each have a 1% chance of failing in a given period.

| | Any drive fails | Critical failure |
| --- | --- | --- |
| 5 single drives | 4.9% | 4.9% |
| 5 redundant pairs (10 drives) | 9.6% | **0.05%** |

Pairs nearly double the number of repairs, but make a critical failure about **100 times** less likely. See the [full calculation](equations.md#redundant-pairs).

**Repair quickly.** Once one drive fails, its pair has no protection. **Hot-swap** parts can be replaced without turning the system off. Large data centres predict failures so that they have enough spare parts and engineers.

### Limits of redundancy

| Limitation | Way to reduce it | Trade-off |
| --- | --- | --- |
| **Shared causes**, such as fire or a power cut, can stop every copy | Separate locations and power supplies | Cost and complexity |
| Copies may have the **same software bug** | Different designs or software | More development and testing |
| **Single points of failure** may remain, such as one power supply | Find and duplicate the critical parts | More equipment |
| A failed copy may not be noticed | Monitoring and alerts | Needs staff to respond |
| Copies do not undo deletion or ransomware | Separate backups | Recovery takes time |

**Key point:** probability calculations assume that failures are **independent**. Shared causes make the real risk higher.

[RAID](../week_3_building_a_system/content.md#raid) uses redundancy for disks.

## Safety-critical systems

A **safety-critical system** is one whose failure could cause serious harm. Examples are found in cars, aircraft, medicine and industry.

**Wrong results can be worse than no results.** If a self-driving car's processor stops, the fault is obvious. If it carries on but steers wrongly, the car may be in more danger.

### Triple modular redundancy

**Triple modular redundancy (TMR)** uses three processors to do the same work, then compares the results.

```text
Sensor data --+--> Processor A --> left  --+
              +--> Processor B --> left  --+--> Compare --> left (2 agree)
              +--> Processor C --> right --+                C is reported as faulty
```

| Processors | If one gives a wrong result |
| --- | --- |
| **One** | The error may not be noticed |
| **Two** | They disagree, so a fault is **detected**, but it is not clear which is wrong |
| **Three** | The other two outvote it, so the system can **continue** |

After a fault, the system should move to a safe state, because it can no longer outvote a second error.

**Limits:** three times the processing hardware, more power, and a comparison unit that must itself be reliable. TMR does not help if all three have the same bug or sensor fault.

### Lock mode and split mode

Some processors for cars, such as Arm's Cortex-A65AE, can work in two ways.

| | Lock mode | Split mode |
| --- | --- | --- |
| What happens | Cores run the **same code** together and compare results | Cores run **different work** |
| Priority | Finding faults | Performance |
| Use | Steering and braking | Less critical work, such as entertainment |
| Cost | Fewer results from the same hardware | A wrong result may not be noticed |

### Graceful degradation

**Graceful degradation** means that a system continues with **reduced speed or features** after a fault, instead of stopping completely.

| Fault in a self-driving car | Response |
| --- | --- |
| One sensor fails | Reduce the maximum speed |
| Two sensors fail | Leave the motorway at the next exit |
| Processor fault | Restart that processor. If this fails, stop somewhere safe |

A **safe mode** is a state in which the system can wait or shut down without causing harm.

**Trade-off:** designers must predict possible failures and test each response. This takes time, and some combinations may be missed.

**Safety vs availability:** continuing is not always best. A web server should usually keep running, while a faulty industrial machine may need to stop. An aircraft in flight cannot simply switch off, so it needs enough redundancy to continue.

## Data resilience

**Data resilience** means that errors in data can be detected and, ideally, corrected. Bits can change because of interference, faulty hardware or cosmic rays. The risk is greater in space, at high altitude and in industrial settings.

| Method | How it works | Limitation |
| --- | --- | --- |
| **Handshake** | The receiver sends the data back to be checked | Uses extra time and bandwidth, and is not always possible |
| **Single parity** | One extra bit for each group, such as a byte | Misses an even number of errors, and cannot say which bit is wrong |
| **Two-way parity** | Parity for each row and column | More extra bits |
| **CRC** | A calculated check value is sent with the data | Detects errors but does not correct them |
| **ECC** | Extra check bits show which bit is wrong | More memory and circuitry |

**Even parity:** set the parity bit so that the total number of 1s is **even**.

```text
E = 01000101   three 1s   parity 1   total is even

One bit changes:   01010101 + 1   five 1s in total    error found
Two bits change:   01010001 + 1   four 1s in total    error MISSED
```

**Two-way parity** finds that second error, because two **columns** no longer match. A single wrong bit can also be located, where the wrong row and column cross. An error may be missed if **four** bits change at the corners of a rectangle. See the [worked example](equations.md#parity-overhead).

**Trade-off:** more check bits catch more errors, but leave less capacity for data. The right balance depends on the harm an undetected error could cause. A brief click in a phone call matters little, but a wrong bit in a financial transaction or guidance command could be serious.

See also [ECC memory](../week_2_making_memories/content.md#error-correcting-codes-ecc) and [CRC in networks](../week_6_computer_networks/content.md#reliability).

## Uninterruptible power supply (UPS)

A **UPS** provides battery power for a short time when the mains supply fails. Without power, a system stops within moments and may lose data.

1. The UPS detects the power cut and supplies power.
2. It tells the computer to begin its shutdown procedure.
3. The computer writes unsaved data from memory to disk, closes files and stops critical processes.
4. A safety-critical system also moves to a safe state.

| | Small UPS | Large installation |
| --- | --- | --- |
| Runs for | Minutes | Possibly hours for critical systems |
| Aim | Shut down safely | Keep critical services running, and shut down the rest |
| Cost | A few hundred pounds | Very expensive |

| Limitation | Way to reduce it |
| --- | --- |
| Batteries run out | Generator, and turning off less important systems |
| Batteries wear out | Regular tests and replacement |
| The UPS can fail too | More than one UPS |
| Covers power problems only | Drive redundancy and backups |

**Judgement:** a UPS mainly **buys time**. Whether to shut down or carry on depends on the harm caused by stopping.

## Layered security

**Layered security** uses several defences together, so that one failure does not expose the whole system. No single tool covers every threat.

| Defence | Stops | Does not stop | Cost |
| --- | --- | --- | --- |
| **[Virus checker](#virus-checkers)** | Known viruses, before they run | New or changing viruses, hardware exploits | Slows data transfers, needs constant updates |
| **[Firewall](#firewalls)** | Unwanted network traffic | Attacks inside allowed traffic, infected USB drives | Rules must be maintained |
| **[Encryption](#encryption)** | Reading stolen or intercepted data | Theft while the data is unlocked, deletion | CPU time, key management |
| **[Validation](#validation-and-hashing)** | Changed or fake data being trusted | Data being read | Small amount of CPU time |
| **[Memory protection](../week_5_memory_management_and_file_systems/content.md#memory-protection)** | One process directly reading another's memory | Side-channel attacks, DMA attacks | Address checks, support in hardware |
| **[Safe code](#defences-against-buffer-overflow)** | Buffer overflow and similar faults | Users being tricked | Development time, small run-time checks |

**How the layers fit together:** a firewall reduces what gets in. A virus checker looks at what does get in. Memory protection and privileges limit the damage if something runs. Encryption makes stolen data less useful, and validation shows if data has been changed.

### Choosing defences

Perfect security is not realistic. Match the protection to the **value of the data**, the **likely threats** and the **cost**.

| System | What matters most |
| --- | --- |
| Online shop | Availability, encrypted payments, protection from denial of service |
| Shared cloud server | Isolation between customers, protection from architectural exploits |
| Office laptop | Virus checker, updates, encrypted drive |
| Factory controller | Isolation from networks, blocked USB devices |

**Main trade-off:** more security usually means less speed, more cost or less convenience.

### Role of the operating system

| What the OS does | How it helps | Limit |
| --- | --- | --- |
| **Isolates processes** | Each has its own [virtual memory](../week_5_memory_management_and_file_systems/content.md#virtual-memory) | Hardware side effects can still leak data |
| **Limits privileges** | Programs must use [system calls](../week_4_operating_system_concepts/content.md#system-calls) for protected actions | A flaw in the kernel affects everything |
| **Controls file access** | [Permissions](../week_5_memory_management_and_file_systems/content.md#file-attributes-and-permissions) decide who can read or change a file | A virus has the rights of the user who ran it |
| **Makes attacks harder** | [Random memory layout](#defences-against-buffer-overflow), firewall features | Raises the effort, but does not remove the flaw |
| **Installs updates** | Closes known flaws | Useless until the update is applied |

**Judgement:** the OS is central, because it controls access to memory, files and devices. It cannot be the only defence. It relies on correct hardware, safe applications and careful users.

## Security threats

A **security threat** is anything that could harm a system or its data. The risk starts when something unsafe can get in, usually through a **network** or **removable storage**.

| Threat | Example |
| --- | --- |
| **Data theft** | Copying customer records to a remote server |
| **Identity theft** | Using stolen personal details |
| **Data corruption** | Deliberately changing or deleting files |
| **Loss of access to data** | Ransomware encrypts files and demands payment |
| **Denial of service** | Fake requests overload a server |
| **Misuse of resources** | An infected computer sends spam |
| **Imitation** | Pretending to be a trusted person or website |

**Isolation trade-off:** a system with no network, no removable devices and only trusted software is very safe, but often not very useful.

### Denial of service

A **denial of service (DoS) attack** overloads a server or network so that real users cannot use it. It attacks **availability**. Data need not be stolen.

| Response | Benefit | Limitation |
| --- | --- | --- |
| Block the attacker's IP addresses | Simple, and saves server resources | Attackers can switch addresses |
| Detect and block automatically | Reacts faster | May block real users |
| Use a cloud provider | Can add servers and has specialist tools | Costs money and depends on the provider |

This is a good argument for [cloud computing](../week_6_computer_networks/content.md#cloud-computing), because most small companies cannot absorb a large attack themselves.

## Viruses

A **virus** is a program written to access or change a system maliciously. It must be **executed** before it can do damage.

**How it gets to run:**

| Route | Example | How to reduce it |
| --- | --- | --- |
| Tricking a user | Opening an email attachment | User training, virus checker |
| Flaw in an application | A web browser runs code without asking | Updates, safe code |
| Flaw reached over the network | Scanning ports for weak systems | Firewall, updates |
| **Boot sector** of a device | Code runs before the OS and its protection start | Allow booting only from the main drive, using BIOS settings |

**What it can do:**

| Steal data | Interfere with data | Misuse the computer |
| --- | --- | --- |
| Log key presses (**key-logger**) | Corrupt files | Send spam |
| Copy files to a remote server | Delete files | Attack other computers |
| Use the camera or microphone | Encrypt files (**ransomware**) | Use up CPU and network capacity |

A quiet virus can be worse than an obvious one. A key-logger in an airline's booking system could collect card numbers for a month before anyone notices.

### Virus vs worm

| | Virus | Worm |
| --- | --- | --- |
| Runs by itself? | No, it adds itself to another program | Yes |
| How it spreads | When the infected program runs | Copies itself to other machines |

"Virus" is often used for both, including in the module text. For example, Sasser is listed as a virus, but behaves as a worm.

### Virus examples

| Name | What it did | What it shows |
| --- | --- | --- |
| **CryptoLocker** | Encrypted files and demanded payment | Encryption can be used by attackers too |
| **ILOVEYOU** | Spread by email attachment, and overwrote files | People can be the weak point |
| **MyDoom** | Used infected computers to overload servers | Infected machines can harm others |
| **Storm Worm** | Turned computers into **bots** (zombies) that sent spam | Curiosity makes users open emails |
| **Sasser** | Scanned network ports and used OS flaws | No user action is needed |
| **Stuxnet** | Said to have damaged Iranian centrifuges, probably through a USB drive | Attacks can cause physical damage, even without a network |

### Virus checkers

A **virus checker** scans incoming data and files for **signatures**: patterns that match known viruses. The aim is to find a virus **before it runs**.

| Limitation | Way to reduce it | Trade-off |
| --- | --- | --- |
| Misses new viruses | Update signatures often | There is always a gap before the update |
| **Polymorphic viruses** change their own code, so copies do not match | Watch for suspicious behaviour as well | Can wrongly flag safe programs |
| Slows data transfers | Check for key patterns, not every byte | Less thorough |
| Cannot fix hardware flaws | Update the OS and processor microcode | May reduce performance |

## Architectural exploits

An **architectural exploit** uses the way hardware works to see data that the operating system should protect. Many are **side-channel attacks**: they work out secrets from side effects, such as **how long something takes**.

| | Virus | Architectural exploit |
| --- | --- | --- |
| What it uses | Tricked users or software flaws | Processor, memory or device behaviour |
| What it does | Often changes files or settings | Often only observes, leaving little trace |
| How it is found | Signatures or behaviour | Very hard to detect |
| How it is fixed | Remove the virus and update the software | Change the OS, microcode or hardware |

An attacker often still needs to run some code or connect a device. The difference is that the **weakness is in the hardware design**.

### Spectre

**Spectre** uses [branch prediction and speculative execution](../week_1_discovering_computer_architecture/content.md#speculative-execution).

1. The attacker causes the processor to guess a branch wrongly.
2. The processor runs instructions that should not have run, and these use secret data.
3. The processor undoes the results, but **traces remain in the cache**.
4. The attacker times memory accesses. Fast accesses show what is in the cache, and so reveal the secret.

**Key point:** undoing the results does not undo the effect on timing.

### TLBleed

The **Translation Look-Aside Buffer (TLB)** stores recent virtual-to-physical address translations. **TLBleed** (2018) uses the TLB as a side channel. Threads that share a core through [Hyperthreading](../week_4_operating_system_concepts/content.md#smt-and-hyperthreading) can share TLB space, so one can learn about another's memory use from timing.

It was made to show that the flaw existed, not to cause harm.

### DMA attack

[Direct memory access](../week_3_building_a_system/content.md#direct-memory-access-dma) lets a device move data without the CPU handling every transfer. In a **DMA attack**, a malicious device is plugged in and reads memory directly. The OS is not involved, so its normal protection does not apply. This can work even if the computer is **locked**.

**Ways to reduce it:** BIOS settings that block such devices, physical security, and an **IOMMU**, which limits the memory each device can reach.

### Why they are hard to stop

| Problem | Why |
| --- | --- |
| **Security tools miss them** | There may be no known signature. The code uses normal instructions |
| **Firewalls do not help directly** | The attack happens inside the computer |
| **They bypass OS protection** | The OS assumes that the hardware keeps processes separate |
| **Fixes are difficult** | Hardware cannot easily be changed after it is sold |
| **They are hard to predict** | Processor features interact in complex ways |

| Mitigation | Benefit | Cost |
| --- | --- | --- |
| OS and microcode updates | Protects existing hardware | Can slow some workloads |
| Turn off Hyperthreading | Stops threads sharing a core | Less throughput |
| Do not share cores between customers | Good for cloud servers | Lower use of hardware |
| Redesign the processor | Fixes the cause | Slow and expensive, and does not help old machines |

**Judgement:** the features that make processors fast also create these risks. Strong protection is worth its cost on a **shared cloud server**. On a single-user computer running trusted software, the risk is lower.

## Firewalls

A **firewall** monitors network traffic and allows or blocks it using **rules**. It can be part of a router, an operating system or a separate device.

| Approach | How it works | Trade-off |
| --- | --- | --- |
| **Allow only known addresses** | Blocks everything else | Safer, but can block real users |
| **Block known bad addresses** | Allows everything else | Easier to use, but misses new attackers |

Rules can also limit access to certain resources or [ports](../week_6_computer_networks/content.md#ports-and-sockets).

| Limitation | What helps |
| --- | --- |
| Allowed traffic can still contain an attack | Virus checker, safe code |
| Cannot stop an infected USB drive | Block devices, train users |
| DoS attackers can change address | Automatic detection, cloud services |
| Does not protect data after it leaves the network | Encryption |
| Badly chosen rules leave gaps | Regular review |

## Encryption and validation

| | Encryption | Validation |
| --- | --- | --- |
| Question it answers | Can anyone else **read** it? | Has it been **changed**? Is it **genuine**? |
| Protects | Privacy | Integrity and authenticity |
| Can it be reversed? | Yes, with the key | A hash cannot |
| Example | AES | SHA |

### Encryption

**Encryption** makes data unreadable without the correct key. It protects data being sent and data being stored.

| Name | Type | Note |
| --- | --- | --- |
| **AES** | One shared key | Fast, so it suits large amounts of data |
| **RSA** | Public and private keys | Slow, so it is often used to exchange a key or to sign data |
| **DES** | One shared key | Old and weak |
| **3DES** | DES used three times | Stronger than DES, but now being replaced by AES |
| **SHA** | Not encryption | A hash, used for validation |

- **No widely used method is completely secure.** The aim is to make breaking it take more time and money than the data is worth.
- **It weakens over time** as computers get faster, so stronger methods and longer keys are needed. Each extra bit **doubles** the number of possible keys. See [key search time](equations.md#time-to-try-every-key).
- **Compare key lengths only within the same type.** RSA needs much longer keys than AES.

| Limitation | Way to reduce it | Trade-off |
| --- | --- | --- |
| Uses CPU time and adds delay | Special instructions or hardware | Similar hardware can help attackers too |
| Useless if the key is stolen | Store and replace keys carefully | More to manage |
| Data is exposed while in use | Memory protection, virus checker | A key-logger may read data before it is encrypted |
| Does not prevent deletion or ransomware | Backups | Storage cost |

See also [file encryption](../week_5_memory_management_and_file_systems/content.md#file-encryption) and [end-to-end vs link encryption](../week_6_computer_networks/content.md#network-security).

### Validation and hashing

**Validation** checks that data is unchanged and comes from the right source.

A **secure hash**, such as SHA, turns data into a short fixed-length value. If the data changes, the hash changes. The original data cannot be recovered from it.

```text
Sender:    file ---> SHA ---> hash A ---- sent securely ----+
Receiver:  file ---> SHA ---> hash B ---> same as hash A? <-+
                                          yes: unchanged
                                          no:  do not trust it
```

**Limitation:** a hash alone does not prove **who** sent the data. An attacker who can replace both the file and its hash will not be noticed. A **digital signature** solves this by using a private key to sign the hash.

**Example:** checking a signed software update stops a changed version from being installed.

## Buffer overflow

A **buffer** is an area of memory that holds data, such as a line of text. A **buffer overflow** happens when a program writes more data than the buffer can hold. The extra data overwrites whatever is next to it.

It is one kind of **out-of-bounds memory reference**: reading or writing outside an array.

**Why it happens in C:**

- C does not check array bounds.
- Local arrays are on the **stack**, near saved registers and the **return address**.
- Functions such as `gets`, `strcpy`, `strcat` and `sprintf` are not told how large the buffer is.

### How the stack is corrupted

```c
void echo() {
    char buf[8];    /* far too small */
    gets(buf);      /* reads a line of any length */
    puts(buf);
}
```

```text
Higher addresses
+--------------------------+
| Caller's saved state     |  byte 32 onwards
+--------------------------+
| Return address           |  bytes 24-31
+--------------------------+
| Unused space             |  bytes 8-23
+--------------------------+
| buf[0] to buf[7]         |  bytes 0-7      | writing goes
+--------------------------+                 v upwards
Lower addresses (stack pointer)
```

| Characters typed | What is overwritten | Likely result |
| --- | --- | --- |
| 0-7 | Nothing outside `buf` | Works |
| 8-23 | Unused space | Seems to work, so the bug is hidden |
| 24-31 | Return address | Function returns to the wrong place |
| 32+ | Caller's state as well | More corruption |

C adds a zero byte to end the text, so 8 characters need **9 bytes**. See the [worked calculation](equations.md#characters-needed-to-overflow-a-buffer).

**Why it is a security risk:** an attacker may choose input that replaces the return address. When the function ends, the program jumps to code of the attacker's choice, with the program's privileges.

**Example:** the 1988 Internet worm used a buffer overflow in `fingerd`, a network service, as one of its four ways in. It then copied itself and used up the machines' resources.

**Reading out of bounds is also dangerous.** The 2014 Heartbleed bug in OpenSSL let attackers read private data from a server's memory.

### Defences against buffer overflow

| Defence | How it works | Limitation |
| --- | --- | --- |
| **Safe code** | Check lengths. Use `fgets`, which is told the maximum size, not `gets` | Programmers can still make mistakes |
| **Stack randomisation** | Puts the stack at a different address on each run | Repeated guesses may succeed, especially on 32-bit systems |
| **Stack protector (canary)** | Puts a random value between the buffer and the saved state, and checks it before returning | Detects the overflow but does not prevent it. Some writes can miss the canary |
| **Non-executable memory** | Stops the processor running code stored on the stack | Attackers may reuse code already in the program |
| **Memory-safe languages** | Check array bounds, as in Java or Python | Some run-time cost, and old code must be rewritten |

- **Address-space layout randomisation (ASLR)** goes further than stack randomisation. It also moves program code, libraries, global variables and the heap.
- ASLR also helps against **security monoculture**, where one attack works on many identical machines.
- A **nop sled** is a run of "do nothing" instructions that gives an attacker a larger target. This reduces the benefit of randomisation. See [attempts needed](equations.md#strength-of-stack-randomisation).

```text
With a canary:

| buf | CANARY | saved state | return address |
  ---overflow--->
      changed, so the program stops before it returns
```

**Judgement:** safe code fixes the **cause**. The other methods limit the **damage** when a mistake remains. Use both, because they have a low run-time cost.

## Debugging with gdb

**gdb** is a debugger. It runs a program under control, so you can pause it and look at registers and memory.

| Command | What it does |
| --- | --- |
| `break echo` | Set a **breakpoint**: pause when `echo` is reached |
| `run` | Start the program |
| `stepi` | Run one machine instruction |
| `next` | Run one line of source code |
| `continue` | Run until the next breakpoint |
| `info registers` | Show the registers |
| `x/4gx $rsp` | Show four 8-byte values from the top of the stack |
| `backtrace` | Show which functions were called to get here |
| `watch x` | Pause when `x` changes |

**Why it helps with memory errors:** the crash often happens **later** than the mistake. gdb lets you work back from the crash to the write that caused it. C code alone does not show what is next to an array in memory.

### Tracing a buffer overflow

For the `echo` function above, given 30 characters:

1. Set a breakpoint in `echo` and run the program.
2. Examine the stack **before** `gets`. Note the return address.
3. Step over `gets` and examine the stack **again**.
4. The return address now contains bytes from the typed text. `gets` is the cause.
5. Replace it with `fgets(buf, sizeof buf, stdin)` and test again with long input.

| Limitation of gdb | What helps |
| --- | --- |
| Shows only what happens with the inputs you try | Test with long and unusual input |
| An overflow may not cause a crash | Tools that check every memory access, such as AddressSanitizer |
| Slow and needs skill | Compiler warnings and code review |
| Finds the bug, but does not protect users | Canaries, ASLR and updates |
