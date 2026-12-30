# Week 7 - Example Answers

Practice questions based on the module's topics unless marked otherwise. For how to pick up marks, see [Practice exam](../practice_exam.md#how-to-pick-up-marks).

## Contents

- [A resilient hospital monitoring system (exam style)](#a-resilient-hospital-monitoring-system-exam-style)
- [Resilience vs reliability](#resilience-vs-reliability)
- [How a UPS supports safety and resilience](#how-a-ups-supports-safety-and-resilience)
- [Redundancy in a self-driving car](#redundancy-in-a-self-driving-car)
- [Choosing an error-checking method](#choosing-an-error-checking-method)
- [Securing an airline booking system (exam style)](#securing-an-airline-booking-system-exam-style)
- [Architectural exploits vs viruses](#architectural-exploits-vs-viruses)
- [How encryption and validation support other defences](#how-encryption-and-validation-support-other-defences)
- [Using gdb to find memory errors](#using-gdb-to-find-memory-errors)
- [Why low-level memory issues matter](#why-low-level-memory-issues-matter)
- [The role of the operating system in security](#the-role-of-the-operating-system-in-security)

## A resilient hospital monitoring system (exam style)

A hospital server stores readings from patient monitors. It uses four drives and needs all of them to work. Each drive has a 2% chance of failing in a year.

**(a) Explain the difference between reliability, resilience and safety in this system.**

**Reliability** is how likely the server is to work without failing. Better drives would improve it. **Resilience** is how well the service continues or recovers after something fails. If a duplicate drive takes over, staff may not notice the fault. **Safety** is about preventing harm to patients.

They are linked, but not the same. A reliable server could still have no backup, so one rare failure would stop it. A resilient server could keep running but show wrong readings, which would be unsafe. The hospital needs all three: few failures, a way to continue, and a safe response when the system cannot be trusted.

**(b) Calculate the chance of a system failure in a year. Then calculate it if each drive is duplicated and the system fails only when both drives in a pair fail. Assume failures are independent and failed drives are not replaced.**

Four single drives:

- $P(\text{no failures}) = 0.98^4 = 0.9224$
- $P(\text{system failure}) = 1 - 0.9224 = 0.0776 =$ **7.76%**

Four pairs:

- One pair fails: $0.02^2 = 0.0004 = 0.04\%$
- $P(\text{system failure}) = 1 - (1 - 0.0004)^4 = 0.0016 =$ **0.16%**

Duplicating the drives makes system failure about **49 times** less likely. However, the chance that at least one of the eight drives fails is $1 - 0.98^8 = 14.9\%$. The hospital must therefore expect more repairs, although far fewer should affect the service.

**(c) Critically analyse the limits of this redundancy.**

The calculation assumes that drives fail independently. In practice, drives bought together may wear out at a similar time. A fire, flood or power fault could also affect both drives in a pair. The real risk may therefore be higher than 0.16%.

The assumption that drives are not replaced works the other way. If staff are warned and can hot-swap a failed drive within hours, there is little time for its partner to fail. The benefit depends on monitoring. If nobody notices the first failure, the pair has no protection left.

Duplicate drives also cover only one type of fault. The server may still have one power supply, processor or network connection, and any of these could stop it. Ransomware or accidental deletion would affect both copies, so separate backups are needed.

Redundancy therefore solves the drive problem well, but it does not make the whole system resilient. The next weakest part becomes the main risk.

**(d) Critically evaluate how the hospital should improve resilience and safety within a limited budget.**

The hospital should start with the failures most likely to harm patients. Duplicate drives are good value, because they reduce a 7.76% risk to 0.16%. They should be used with alerts and spare drives.

A UPS should come next. A power cut could stop every component at once, however many drives there are. A small UPS gives time to save data and shut down. That protects data, but not the monitoring service, so critical equipment also needs a longer supply, such as a generator.

A second server in another location would protect against fire and hardware failure. It costs much more, and the two copies must be kept up to date. It may be justified here, but not for the hospital's public website.

The system should also degrade gracefully. If the server fails, bedside monitors should continue to work and sound alarms, even if central records are unavailable. This may matter more to patients than expensive server hardware. Staff also need a clear warning that central readings have stopped, because old readings could be mistaken for current ones.

Overall, the best plan combines cheap redundancy, power protection and a safe fallback. Extra spending should follow the risk to patients, not simply duplicate every component. Regular tests are needed, because an untested backup may not work.

**Key points:** three separate terms; correct method for no failures; pairs reduce critical failures but increase repairs; independence; single points of failure; UPS buys time; graceful degradation; cost matched to harm.

## Resilience vs reliability

**How does resilience differ from reliability, and why does this matter when designing critical systems?** (Lesson 2 reading question)

Reliability is how likely a system is to work without failing. It can be described using a failure rate or MTBF. Resilience is the ability to continue, adapt and recover when a failure or disruption happens. Reliability tries to prevent problems, while resilience deals with those that still occur.

The difference matters because no component is perfect. An MTBF of 50,000 hours is only an average, so one drive may fail much earlier. Risk also grows with size. If each of five drives has a 1% chance of failing, the chance of at least one failure is 4.9%. Using redundant pairs increases the chance of a drive failure to 9.6%, but reduces the chance of a critical failure to about 0.05%. The parts fail more often in total, yet the service is more resilient.

Resilience also covers events that component ratings do not, such as power cuts, attacks and human error. These need different responses, including a UPS, backups and recovery plans.

In a critical system, the way it fails matters too. A self-driving car should not simply stop in traffic. It should detect the fault, reduce its speed and reach a safe place.

Resilience costs more and adds complexity, which can create new faults. A home computer may need only a backup. An aircraft needs much more. The best design uses reliable parts, then plans for their failure.

**Key points:** prevention vs response; MTBF is an average; calculation showing the difference; disruptions beyond component failure; safe failure; cost matched to risk.

## How a UPS supports safety and resilience

**How do technologies such as UPS systems contribute to safety and resilience?** (Lesson 2 reading question)

A UPS supplies battery power when the mains fails. This gives the system time to respond. It can warn the computer, which then writes unsaved data to disk, closes files and stops critical processes. Without it, data in memory would be lost and files could be damaged.

It also helps to keep services running. A brief power cut may not be noticed at all. In a large data centre, important systems may run for hours, while less important ones are shut down to save power.

The benefit to safety depends on what the system controls. For an office computer, a UPS mainly prevents lost work. For an industrial machine, it can provide enough power to move to a safe position. In a hospital, it can keep equipment working until a generator starts.

A UPS has limits. Its batteries run out and wear out, so it needs testing. It protects only against power problems, and could itself become a single point of failure. It does not replace redundant drives, backups or a generator. Large systems are also expensive.

A UPS is therefore an important part of a resilient system, but not a complete solution. A small one is good value because it prevents sudden failure. Longer protection is justified where a loss of service could cause serious harm.

**Key points:** buys time; orderly shutdown; continuity; safe state; limited to power problems; cost and testing.

## Redundancy in a self-driving car

**Critically evaluate the use of three processors to control a self-driving car's steering.**

With one processor, a fault could cause the car to lose control. A processor that gives wrong results may be more dangerous than one that stops, because the fault is less obvious.

Three processors can run the same steering calculation and compare results. If one disagrees, the other two outvote it and the car can keep steering. Two processors could detect a disagreement, but would not know which was right. The third processor therefore allows the car to continue, not just detect the fault.

If each processor had a 1% chance of failing, the chance of at least two failing would be about 0.03%. The car would also need only enough time to pull over, so a second random failure in that period is very unlikely.

This calculation assumes independent failures. A fire, electrical fault or shared software bug could affect all three. They may also agree on a wrong answer if they use the same faulty sensor. The comparison unit is another possible point of failure. Different sensors, separate power supplies and careful testing reduce these risks.

Three processors also cost more and use more power. Modern designs can lock cores together for critical work and let them work separately for other tasks. This means the cost of redundancy is paid only where it is needed.

Triple redundancy is justified for steering, because the possible harm is severe. It would be excessive for entertainment. It should be combined with graceful degradation, so that the car slows down and stops safely after a fault.

**Key points:** wrong results vs stopping; two detect, three continue; independence; shared causes; cost; lock and split modes; safe stop.

## Choosing an error-checking method

**Compare single parity with two-way parity for sending the 5-byte message HELLO. When is the extra cost worthwhile?**

Single parity adds one bit to each byte. The message has 40 data bits and 5 check bits, so the overhead is $5 \div 40 = 12.5\%$. It detects one wrong bit in a byte. If two bits in the same byte change, the number of 1s is still even, so the error is missed.

Two-way parity adds a check bit for each row and column, plus one for the corner. This gives 14 check bits and 54 bits in total. The overhead is $14 \div 40 = 35\%$, and only $40 \div 54 = 74.1\%$ of the bits are data.

The extra bits give much better protection. Two errors in one row show up in two columns. A single wrong bit can also be located and corrected. Some errors can still be missed, such as four wrong bits at the corners of a rectangle, but this is much less likely.

The better choice depends on the link and the data. In a phone call, a wrong bit may cause only a brief click, so extra checking would waste capacity. In a financial transaction or spacecraft command, one wrong bit could be serious. If data can easily be sent again, detecting an error may be enough. If it cannot, correction is more valuable.

Two-way parity is therefore worthwhile when errors are likely or costly. In practice, networks often use a CRC, which detects common errors well with few extra bits.

**Key points:** both overheads; what each misses; detection vs correction; cost of an undetected error; CRC as an alternative.

## Securing an airline booking system (exam style)

An airline takes bookings online and by phone. Staff type customers' card numbers into office computers. The booking server runs on shared cloud hardware and includes an older program written in C.

**(a) Explain three security threats to this system.**

A **key-logger** could record card numbers as staff type them. It might arrive in an email attachment and run quietly for weeks, so many customers could be affected before anyone notices.

A **denial of service attack** could flood the server with fake requests. No data need be stolen, but real customers could not book, and the airline would lose sales.

An **architectural exploit** could affect the shared cloud hardware. Another customer's program might use side effects, such as cache timing, to work out data belonging to the airline.

These threats harm different things. The first and third threaten privacy, while the second threatens availability. One defence will therefore not be enough.

**(b) The C program reads a name into an 8-byte buffer. There are 16 unused bytes between the buffer and the return address. Find the longest safe name and the shortest name that corrupts the return address. Explain the risk.**

- C adds a zero byte to end the text, so $n$ characters use $n + 1$ bytes.
- Longest safe name: $8 - 1 =$ **7 characters**
- Distance to the return address: $8 + 16 = 24$ bytes
- Shortest name that corrupts it: $n + 1 > 24$, so **24 characters**

Names of 8 to 23 characters are written outside the buffer, but only into unused space. The program seems to work, so testing may miss the bug. From 24 characters, the function may return to the wrong address and crash. An attacker could choose the input so that it jumps to code they control. That code would have the same privileges as the booking program.

**(c) Critically analyse how well a firewall and a virus checker would protect this system.**

A firewall would block unwanted connections and could limit the database to known addresses. This gives attackers fewer ways in. However, the booking website must accept requests from the public. An overlong name sent to the C program would arrive as normal, allowed traffic. A firewall can also block addresses used in a denial of service attack, but attackers can switch to new ones.

A virus checker could stop a known key-logger before it runs. This is valuable, because staff open emails every day. It depends on signatures, so a new or polymorphic virus may be missed until an update arrives. It also slows data transfers.

Neither tool deals well with an architectural exploit. The attack happens inside the processor, uses normal instructions and may leave little trace.

Both tools are therefore necessary, but not sufficient. They reduce common attacks at a reasonable cost. They do not fix the unsafe C code or the weakness in shared hardware.

**(d) Critically evaluate a security plan for the airline, including its effect on performance.**

The first priority should be fixing the C program, because it can be reached by the public. Checking input lengths removes the cause and costs almost nothing at run time. Canaries and ASLR should also be used in case other mistakes remain.

Card data should be encrypted when sent and stored. This uses CPU time, but hardware support reduces the delay, and the harm from stolen cards would be much greater. Encryption would not stop a key-logger, which reads the number before it is encrypted. Office computers therefore also need virus checkers, updates and limited user privileges.

The cloud provider can add servers during a denial of service attack, which the airline could not easily do itself. The disadvantage is shared hardware. Updates reduce the risk from architectural exploits, but may slow the server. Paying for a dedicated machine gives better isolation, but costs more. It is reasonable for the payment system, but not for public pages such as flight times.

Overall, a layered plan is best. The strongest and most expensive protection should be used for card data, with cheaper measures elsewhere. Some risk will remain, so the airline also needs monitoring and tested backups.

**Key points:** different threats harm privacy or availability; the zero byte in the calculation; a hidden bug; allowed traffic can carry an attack; signatures miss new viruses; fix the cause as well as limiting damage; match cost to the value of the data; remaining risk.

## Architectural exploits vs viruses

**How do architectural exploits differ from software threats such as viruses, and why might they be harder to deal with?** (Lesson 1 reading question)

A virus is a malicious program. It usually depends on tricking a user or using a software flaw, and then changes, steals or locks data. ILOVEYOU, for example, spread through email attachments and overwrote files. Once a virus is known, a virus checker can look for its signature, and a software update can close the flaw.

An architectural exploit uses the behaviour of the hardware. Spectre causes a processor to run instructions speculatively using data that should be private. The results are undone, but traces stay in the cache and can be found by timing. TLBleed uses timing in the TLB in a similar way. A DMA attack uses a plugged-in device to read memory without involving the OS.

These attacks are harder to deal with for three reasons. First, common tools are not designed to find them. They may use normal instructions and change no files, while a firewall sees only network traffic. Second, they bypass a basic assumption of the OS, which is that the hardware keeps processes separate. Third, processors cannot easily be changed after they are sold. OS and microcode updates help, but can reduce performance. Turning off Hyperthreading also reduces throughput.

This does not make them the greatest risk for everyone. They need a lot of skill, and viruses are far more common. For a home user, updates and care with email matter more. For a cloud provider, whose customers share processors, architectural exploits are a serious concern.

**Key points:** software flaw vs hardware behaviour; Spectre or TLBleed explained; limits of signatures and firewalls; fixes cost performance; the risk depends on the system.

## How encryption and validation support other defences

**How do encryption and validation support firewalls and virus checkers in a strong security strategy?** (Lesson 1 reading question)

Firewalls and virus checkers try to keep threats out. A firewall filters network traffic, and a virus checker looks for known malicious code. Both can fail. Encryption and validation protect the **data itself**, even when it is outside the network or another defence has failed.

Encryption protects privacy. A firewall cannot protect a card number once it has left the network. If it is encrypted, someone who intercepts it cannot read it in a useful amount of time. Encryption also protects files on a stolen laptop.

Validation protects integrity. A secure hash, such as SHA, changes if the data changes. It can show that a system file or download has been altered, even if the virus checker did not recognise the virus. A hash alone does not prove who sent the data, because an attacker could replace both. A digital signature is needed for that.

They also have limits. A key-logger can read data before it is encrypted, and ransomware can encrypt files that are already encrypted. Encrypted traffic is also harder for a firewall to inspect. Both methods use CPU time, although hardware support reduces this.

The methods therefore work best together. Firewalls and virus checkers reduce the chance of an attack. Encryption reduces the harm if data is stolen, and validation shows when it should not be trusted. Backups are still needed to recover lost data.

**Key points:** keeping threats out vs protecting the data; data in transit; privacy vs integrity; hash vs signature; what each misses; CPU cost.

## Using gdb to find memory errors

**How can a tool such as gdb help to find the cause of out-of-bounds memory errors and buffer overflows?** (Lesson 1 reading question)

Memory errors are difficult to find because the program often fails some time after the mistake. The C code also does not show what is stored next to an array. gdb helps by pausing the program and showing its registers and memory.

For example, a function has an 8-byte buffer and reads a line using `gets`. With 30 characters of input, it crashes when the function returns. This makes the return look like the problem.

In gdb, the programmer sets a breakpoint in the function and examines the stack before `gets` runs. They note the return address. They then step over `gets` and examine the stack again. The return address now contains bytes from the typed text. This shows that `gets` wrote beyond the buffer, and that the crash was only a symptom. The fix is to use `fgets` with the size of the buffer.

gdb has limits. It shows only what happens with the input being tested. With 10 characters, the same bug would overwrite unused space and might not be noticed. It also needs time and skill, and does not protect users after release. It should be used with testing on long input, tools that check every memory access, and compiler protection such as canaries.

**Key points:** cause vs symptom; breakpoint, step and examine; a specific example; the fix; limited to tested input.

## Why low-level memory issues matter

**Why is it important to understand low-level memory issues when writing secure software?** (Lesson 1 reading question)

Small memory mistakes can become serious security flaws. C does not check array bounds, and local arrays are stored on the stack near the return address. If input is longer than the buffer, it can change where the program goes next. This cannot be seen from the C code alone, so programmers need to understand how memory is arranged.

The consequences are real. In 1988, the Internet worm used a buffer overflow in a network service called `fingerd` as one of its ways into computers. It copied itself and used up their resources. In 2014, the Heartbleed bug in OpenSSL let attackers read private data from servers, because a length was not checked. The first involved writing out of bounds, and the second involved reading.

Compilers and operating systems now help. Canaries detect a damaged stack, while ASLR makes addresses harder to guess. However, they make attacks harder without removing the mistake. On a 32-bit system, for example, a stack range of $2^{23}$ bytes can be covered in 32,768 attempts using a 256-byte nop sled.

A memory-safe language prevents many of these errors by checking bounds. This has some run-time cost, and replacing old C code is expensive. C is still useful for operating systems and small devices, where control of memory matters. In those cases, all outside input should be checked, and the automatic protections should also be used.

**Key points:** no bounds checks; the stack and return address; real examples; protections reduce the risk but do not fix the cause; trade-off between safety, speed and control.

## The role of the operating system in security

**Critically evaluate the role that an operating system can and should play in security.**

The operating system is well placed to provide security, because it controls access to memory, files and devices. Virtual memory gives each process its own address space, so one program cannot directly read another's data. User mode stops programs from controlling hardware themselves, and system calls let the kernel check each request. File permissions limit who can read or change data. Many systems also include a firewall and ASLR.

These protections have limits. A virus run by a user normally has that user's rights, so it can encrypt their files without breaking any rules. If the user is an administrator, the damage could be greater. A flaw in the kernel is especially serious, because kernel code can reach everything. The OS also relies on the hardware. Spectre can reveal private data through cache timing, and a DMA attack can avoid the OS completely.

There is also a balance to find. More checks can slow the system, and too many warnings may lead users to ignore them. A strict system suits a bank better than a home computer.

The OS should therefore provide safe defaults: separate processes, few privileges, quick updates and protection against common attacks. It should not be the only defence. Applications must check their input, hardware must keep processes separate, and users need training. The OS is the foundation of security, but not a complete solution.

**Key points:** isolation, privileges and permissions; a virus has the user's rights; reliance on hardware; safety vs speed and convenience; a clear judgement on what the OS should and cannot do.
