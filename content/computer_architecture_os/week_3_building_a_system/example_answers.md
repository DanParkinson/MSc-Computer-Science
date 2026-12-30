# Week 3 - Example Answers

Practice questions based on the module's topics unless marked otherwise. For how to pick up marks, see [Practice exam](../practice_exam.md#how-to-pick-up-marks).

## Contents

- [Magnetic disk essay (practice exam)](#magnetic-disk-essay-practice-exam)
- [Choosing a RAID level (exam style)](#choosing-a-raid-level-exam-style)
- [How SSD limitations affect storage design](#how-ssd-limitations-affect-storage-design)
- [Choosing storage for a high-performance system](#choosing-storage-for-a-high-performance-system)
- [Why dual-actuator hard disks have become useful](#why-dual-actuator-hard-disks-have-become-useful)
- [Bus efficiency (exam style)](#bus-efficiency-exam-style)
- [Bus concurrency in a file server (exam style)](#bus-concurrency-in-a-file-server-exam-style)
- [Ethernet packet size and performance (exam style)](#ethernet-packet-size-and-performance-exam-style)
- [How CSMA/CD works and where it fails](#how-csmacd-works-and-where-it-fails)
- [Choosing between wired and wireless connections](#choosing-between-wired-and-wireless-connections)
- [How novel interfaces affect accessibility and productivity](#how-novel-interfaces-affect-accessibility-and-productivity)
- [System bus vs dedicated bus](#system-bus-vs-dedicated-bus)
- [General-purpose vs embedded bus standards](#general-purpose-vs-embedded-bus-standards)
- [Polling, interrupts and DMA](#polling-interrupts-and-dma)
- [Trade-offs of memory-mapped I/O](#trade-offs-of-memory-mapped-io)

## Magnetic disk essay (practice exam)

*Practice exam, question 4. Suggested length: 150-200 words for (d). A disk spins at 5,400 RPM with 200 sectors of 512 bytes per track. Ignore seek time, waiting for the first sector, gaps and controller overhead.*

**(a) Find the time for one revolution.**

Revolutions per second = 5,400 / 60 = 90

Time for one revolution = 1 / 90 = 0.01111 s = **11.11 ms**

**(b) Find the transfer time per sector and per byte.**

Time per sector = 11.11 ms / 200 = 0.05556 ms = **55.56 µs**

Time per byte = 55.56 µs / 512 = 0.1085 µs = **108.5 ns**

**(c) Find the transfer rate, and verify the conversions.**

Bytes per revolution = 200 × 512 = 102,400 bytes

Transfer rate = 102,400 × 90 = **9,216,000 bytes/s**

Decimal = 9,216,000 / 1,000,000 = **9.216 MB/s**

Binary = 9,216,000 / 1,048,576 = **8.789 MiB/s**

Check: 9.216 × 1,000,000 and 8.789 × 1,048,576 both give about 9,216,000 bytes/s. They are the same speed in different units.

**(d) Critically evaluate three reasons why real performance may differ.**

The rotational period is one full turn, 11.11 ms. Average rotational latency is the wait for a sector to arrive, usually half a turn, or 5.56 ms. Sustained transfer rate is the speed once continuous reading has begun. The 9.216 MB/s figure describes only this last stage.

First, positioning delays were ignored. Reading one random sector takes 0.056 ms, but average latency alone adds 5.56 ms. The effective rate falls to about 0.09 MB/s, even before seek time. This is the most serious effect for small, scattered reads.

Second, files may be fragmented. Each separate piece can need another seek and rotation, so the delay is repeated. Large contiguous files are affected much less.

Third, sectors per track are not constant. With zoned bit recording, outer tracks hold more sectors and transfer faster than inner ones, so one figure cannot represent the whole disk.

Sector gaps and controller overhead reduce the rate further, although cached data may be returned faster. The result is therefore a reasonable estimate for long sequential reads, but very misleading for random access.

**Key points:** units and working, three terms clearly separated, a figure showing the effect of latency, each reason explained rather than listed, effect of the assumptions, judgement by access pattern.

## Choosing a RAID level (exam style)

*A company has six 4 TB disks. It needs storage for a payment database with many small writes, and for a video archive that is mostly read.*

**(a) Calculate the usable capacity for RAID 0, 1, 5 and 6, and state how many failures each survives.**

| Level | Working | Usable | Failures survived |
| --- | --- | --- | --- |
| RAID 0 | 6 × 4 | 24 TB | None |
| RAID 1 | (6 × 4) / 2 | 12 TB | One per mirrored pair |
| RAID 5 | (6 - 1) × 4 | 20 TB | Any one |
| RAID 6 | (6 - 2) × 4 | 16 TB | Any two |

**(b) Critically analyse the effect of parity on performance.**

Parity protects data using less space than a full copy, but makes small writes slower. In RAID 5, the system must read the old data and old parity, then write the new data and new parity. One small write therefore becomes four disk operations. RAID 6 does more still, because it updates two parity blocks.

The effect depends on the workload. A large write covering a whole stripe can calculate parity from the new data alone, so it avoids the extra reads. Normal reads do not need parity, so RAID 5 and 6 perform well when reading.

**(c) Critically evaluate which level suits each workload.**

RAID 1 suits the payment database. It has no parity penalty, reads can use either copy, and recovery is a simple copy. Its cost is high, as half the capacity is lost, but this is justified because payment data is critical.

RAID 5 or 6 suits the video archive, where reads are common and capacity matters. RAID 5 gives 4 TB more space. RAID 6 is safer because a second disk can fail during a long rebuild without losing data. If the videos cannot be replaced, RAID 6 is the better choice.

RAID 0 should be rejected for both, because any single failure would lose everything. All of these options also need a separate backup, since RAID does not protect against deletion or corruption.

**Key points:** correct capacities, two reads and two writes, small vs large writes, level matched to workload, trade-off for each, RAID is not a backup, judgement.

## How SSD limitations affect storage design

SSDs have no moving parts, so they avoid the seek and rotational delays of hard disks. They bring two different problems: writes can slow down as the drive fills, and cells wear out.

Writing is difficult because flash is written in small pages but erased in large blocks. Changing one 4 KB page may mean rewriting a 512 KB block. Designers reduce this with spare capacity and TRIM, which lets the drive erase unused data early. The cost is less usable space and a more complex controller.

Wear occurs because each cell allows a limited number of writes. Wear-levelling spreads them across the drive, so no area fails early. A cache can also combine repeated writes. Ordinary users rarely reach the limit: at 10 GB a day, a drive rated for 300 TB lasts about 82 years. A server writing 500 GB a day would reach it in under two years.

Maintenance also differs. Hard disks benefit from defragmentation, but on an SSD it gives little speed and adds wear. Instead, the remaining write life should be monitored.

SSDs are therefore the better choice for most active data. For very write-heavy work, a high-endurance SSD or a hard disk array may be more suitable.

**Key points:** both limitations explained, a solution and trade-off for each, lifetime figures, HDD vs SSD maintenance, judgement by workload.

## Choosing storage for a high-performance system

Storage for high-performance computing must supply data quickly enough to keep many processors busy. The main factors are latency, throughput, reliability, endurance and cost.

SSDs suit active data. They reach data in about 0.1 ms, compared with several milliseconds for a hard disk, and handle many requests at once. They are also affected much less by fragmentation. Their weaknesses are higher cost per terabyte and limited writes, which matter when large temporary files are created constantly.

Hard disks remain useful for very large datasets that are read in order. Their cost per terabyte is lower, and several disks in RAID can provide high throughput. They perform poorly when many programs read small, scattered files.

Remote storage offers capacity that can grow easily, along with managed backups. However, network delay could leave processors idle, so it is better for archives and sharing results than for data in active use.

A tiered design is the best compromise: SSDs for active data, RAID hard disks for large datasets, and remote storage or tape for backup. The first priority should be matching storage to the access pattern, since the fastest drive is poor value if the data is rarely used.

**Key points:** several factors, HDD and SSD compared, access pattern, wear, remote latency, tiered solution, judgement.

## Why dual-actuator hard disks have become useful

A normal hard disk moves all its heads together, so it can only serve requests one position at a time. Capacity has grown much faster than access speed. A 20 TB drive therefore has to serve far more data with roughly the same number of requests per second.

A dual-actuator drive has two sets of heads that move independently. It can read from two areas at once, so makers claim about twice the sequential throughput. This makes very large drives more practical in data centres, where many users share the same disks.

It does not solve every problem. One small request still waits for a seek and a rotation, so its latency is unchanged. The work must also be spread across both actuators. The drive uses more power and is more complex. An SSD remains far faster for random access.

The idea was not widely adopted earlier because smaller drives could keep up, so the extra cost was harder to justify. Larger capacities and competition from SSDs have changed that. Dual actuators are therefore a good fit for large, shared storage where cost per terabyte matters, but not for tasks that need low latency.

**Key points:** performance per terabyte, throughput vs latency, limits, why the market changed, comparison with SSD, judgement.

## Bus efficiency (exam style)

*A 32-bit bus runs at 100 MHz. Each transaction has 6 cycles of protocol overhead and then transfers one word per cycle.*

**(a) Calculate the raw bandwidth, and the efficiency and transfer rate for single words.**

Raw bandwidth = 100 × 10⁶ × 4 bytes = 400 MB/s

Efficiency = 1 / (1 + 6) = 14.3%

Transfer rate = 400 × 1/7 = 57.1 MB/s

**(b) Repeat for blocks of 32 and 128 words, and find how long each holds the bus.**

| Words | Cycles | Efficiency | Rate | Bus held for |
| --- | --- | --- | --- | --- |
| 32 | 38 | 84.2% | 336.8 MB/s | 0.38 µs |
| 128 | 134 | 95.5% | 382.1 MB/s | 1.34 µs |

**(c) Critically analyse how block size affects performance.**

Every transaction pays the same 6 cycles, however much data it carries. A single word wastes most of its time on arbitration and turnaround, while a larger block spreads that cost. This is why 32-word blocks are almost six times faster.

The gains then shrink. Moving from 32 to 128 words raises the rate by only 13%, but holds the bus about 3.5 times longer. Other devices must wait, so an audio stream or urgent sensor reading could be delayed. Large blocks may also carry data that is never used. The calculation is a best case, because it assumes full blocks and no delays from memory.

**(d) Critically evaluate two ways to improve performance.**

DMA allows a device to send large blocks without the CPU moving each word. This suits disks and also frees the CPU. However, it still occupies the bus, so block length should be limited to keep waiting times fair.

A bus bridge would move I/O devices to a separate bus. Transfers between them would no longer compete with the CPU, and both buses could work at once. It adds cost, and gives less benefit when most traffic has to cross the bridge.

If only one device needs high throughput, DMA with moderate blocks of about 32 words is a sensible first choice. If several devices compete constantly, a separate bus is better because it adds capacity rather than sharing the same amount.

**Key points:** units and working, fixed overhead spread over the payload, diminishing returns, latency and fairness, limits of the model, a trade-off for each solution, judgement.

## Bus concurrency in a file server (exam style)

*A file server has a 100 MB/s system bus, and the CPU uses 50 MB/s of it. The design is changed so that two bus bridges each connect a 400 MB/s I/O bus holding two 200 MB/s disks and a 400 MB/s network card. Each bridge carries 2 MB/s of control traffic.*

**(a) Calculate the file server capacity before and after.**

Before = 100 - 50 = 50 MB/s

After = 2 × (400 - 2) = 796 MB/s, about 16 times higher

System bus left for the CPU = 100 - (2 × 2) = 96 MB/s

**(b) Critically analyse why the original design performs poorly.**

All traffic shares one bus, which can carry only one transaction at a time. Data sent from disk to network competes with the CPU's instruction and data fetches. The disks could supply far more than 50 MB/s, so the bus is the bottleneck, not the devices. The effect works both ways, because heavy file traffic also delays the CPU.

**(c) Critically evaluate the bridged design.**

The bridges allow three buses to work concurrently. File data moves directly from disk to network without using the system bus, so both the server and the CPU gain. Each I/O bus is also balanced, as two disks supply about as much as the network card can send.

However, 796 MB/s is a best case. It needs both buses to be busy all the time, with data that does not need the CPU. If files had to be encrypted by the CPU or copied through main memory, they would cross the bridge and the 100 MB/s system bus would limit performance again. The design also costs more and is more complex.

It is a strong choice for a busy file server, where most traffic is disk to network. It would be poor value for a desktop computer that rarely uses several devices heavily at once.

**Key points:** correct subtraction of control traffic, shared bus as the bottleneck, concurrency, balanced devices, best case vs reality, judgement by workload.

## Ethernet packet size and performance (exam style)

*Ten devices share a 100 Mbit/s Ethernet cable. Each packet has 18 bytes of overhead.*

**(a) Calculate the efficiency, useful data rate and transmission delay for payloads of 100 and 1500 bytes.**

| | 100 bytes | 1500 bytes |
| --- | --- | --- |
| Efficiency | 100 / 118 = 84.7% | 1500 / 1518 = 98.8% |
| Useful rate | 84.7 Mbit/s | 98.8 Mbit/s |
| Delay | 118 × 8 / (100 × 10⁶) = 9.44 µs | 1518 × 8 / (100 × 10⁶) = 121.4 µs |

**(b) Nine other devices each send one packet first. How long does the tenth wait? Ignore collisions.**

100-byte payloads: 9 × 9.44 = 85 µs

1500-byte payloads: 9 × 121.4 = 1,093 µs, about 1.1 ms

**(c) Critically analyse the choice of packet size.**

Every packet carries the same 18 bytes of overhead, so larger payloads waste a smaller share of the bandwidth. The 1500-byte payload raises the useful rate by about 17%. However, each packet occupies the cable almost 13 times longer, so other devices wait longer too.

The best size depends on the application. A backup cares about total throughput, so large packets are suitable. An online game sends small, urgent updates, so short packets give better response even though bandwidth is lost. The calculation also ignores collisions. With ten busy devices, retries would lower both useful rates and make the wait less predictable.

**(d) Critically evaluate two ways to improve this network.**

A bridge could split the ten devices into two groups. Fewer devices would then compete on each cable, and both groups could send at once. This works best when most traffic stays inside a group. It costs little, but traffic crossing the bridge still uses both cables.

ATM reserves a time slot for each device. This gives a guaranteed share and a predictable wait, which suits voice or control systems. However, slots may be wasted when a device has nothing to send, and changing technology would cost more.

For a general office, a bridge is the better first step because it is cheap and reduces collisions. Where a deadline must always be met, reserved time is worth its lower efficiency.

**Key points:** overhead included, bytes changed to bits, throughput vs latency, packet size matched to application, collisions as a limit of the model, trade-off for each solution, judgement.

## How CSMA/CD works and where it fails

CSMA/CD lets devices share an Ethernet cable without a central controller. A device first checks whether the cable is in use. If it is free, the device starts sending while watching the signal. If the signal differs from what it sent, another device is also transmitting and a collision has occurred. Both stop, wait for a random time and try again.

The random wait is essential. Without it, both devices would restart together and collide repeatedly.

The method works well when traffic is light. Collisions are rare, so a device can send almost immediately, and there is no cost for managing turns. As more busy devices are added, collisions rise sharply. Retries use bandwidth without delivering data, and the network can become saturated.

The larger concern for some systems is predictability. There is no guaranteed maximum wait, because a device could be unlucky several times. This may be acceptable for web browsing, but not for a control system that must respond before a deadline.

CSMA/CD is therefore a simple and efficient choice for light, general use. Busy networks should be divided with bridges, and safety-critical systems need reserved time or a modified standard.

**Key points:** the three stages, reason for random back-off, light vs heavy load, non-deterministic timing, solutions, judgement by workload.

## Choosing between wired and wireless connections

Wired Ethernet usually offers higher and more consistent speed. It is less affected by interference and harder to intercept without physical access. This suits servers and desktop computers, which move large amounts of data and rarely change position. The drawbacks are the cost of cabling and the lack of mobility.

WiFi removes the cables and allows laptops and phones to move around a building. However, radio signals suffer from interference and may be weak in some rooms. Errors force data to be sent again, so the useful rate can be well below the advertised rate. Signals also travel beyond the building, so encryption is needed.

Protocol overhead affects both. Headers, error checks and waiting for access all reduce useful bandwidth. Small packets make this worse, but improve response time.

Bluetooth fills a different role. Its low power suits keyboards and wearables, but its range and speed are too limited for a file server.

Most organisations should combine them: Ethernet for servers and fixed equipment, WiFi for mobile users and Bluetooth for small personal devices. The choice should follow the data rate, mobility, security and power needs of each device.

**Key points:** speed, reliability, mobility, security, effect of retransmission and overhead, Bluetooth's role, combined solution, judgement.

## How novel interfaces affect accessibility and productivity

Traditional peripherals such as keyboards and mice are cheap, accurate and familiar, but they assume that the user can make precise hand movements. Newer interfaces use speech, touch, gesture or body movement.

They can improve accessibility. Voice control helps people who cannot easily type, while touch feedback can support people with limited vision. They can also improve productivity in suitable tasks. A surgeon could view scans using gestures without touching a surface, and a trainee could practise a dangerous job in virtual reality.

The benefits depend on the task. Speech is a poor choice in a noisy or shared office, and gestures can be tiring and imprecise. For writing or detailed editing, a keyboard and mouse may still be faster. These systems also need more processing and bandwidth, because delay quickly makes them uncomfortable to use. Cameras, microphones and biometric scanners raise privacy concerns as well.

Novel interfaces should therefore add choices rather than replace existing ones. They are most valuable when they remove a real barrier or suit a task better than a keyboard and mouse.

**Key points:** accessibility and productivity both covered, examples, processing and latency, privacy, limits by task, judgement.

## System bus vs dedicated bus

A system bus connects many devices through one shared set of wires. A dedicated bus connects particular devices, such as a CPU and GPU, without using the system bus.

The system bus is cheap and flexible because a new device can use the existing connection. Its weakness is contention: only one transaction can happen at a time, so each added device leaves less bandwidth for the others. This limits both performance and scalability.

A dedicated bus avoids that competition. Its bandwidth and delay are more predictable, which suits graphics work that moves data continuously. It also relieves the system bus. However, each connection needs its own wiring and interface, so linking every device this way would be expensive and hard to fit on a motherboard.

Most systems therefore combine them. A bus hierarchy uses bridges for ordinary devices and keeps dedicated links for the few that need very high bandwidth. This gives most of the performance benefit without the cost of dedicated links everywhere.

**Key points:** both defined, contention, scalability, cost, example device, combined approach as the judgement.

## General-purpose vs embedded bus standards

A bus standard defines signals and protocols so that devices from different manufacturers can work together. The best standard depends on the application.

General-purpose computers need speed and convenience. PCI connects internal cards, while USB connects external devices. USB supports plug-and-play and supplies power, which makes it easy to use. The price is a more complex protocol, and small transfers are inefficient. A 1-byte USB 1.0 packet is only about 19% efficient.

Embedded systems often send small amounts of data and care more about cost and reliability. I2C needs just two wires, so it suits a heating controller with a sensor, keypad and display. It is slow, but these devices need little bandwidth. CAN is designed for vehicles and factories. It uses differential signalling to cancel electrical noise, and one shared bus reduces wiring.

Using USB in place of CAN in an engine would offer speed that is not needed without the same focus on noise resistance. Using I2C for a disk would be far too slow. The right choice therefore matches the bus to the data rate, environment and cost of the system, rather than simply choosing the fastest.

**Key points:** purpose of a standard, needs of each application, a feature linked to each need, trade-offs, judgement by application.

## Polling, interrupts and DMA

A CPU must know when a device needs attention and then arrange for data to be moved. Polling and interrupts handle the first task, while DMA improves the second.

With polling, the CPU repeatedly reads the device's status register. It is simple and predictable, but wastes time when nothing has happened. With interrupts, the device signals the CPU only when needed. This suits a keyboard, where events are rare. However, each interrupt stops the current program, so very frequent interrupts can become a burden.

DMA lets a device become bus master and move a block of data itself. For a disk read, the CPU sends the request and then runs other work. The controller transfers the data to memory and raises one interrupt at the end. Without this, a 1 GHz CPU could waste about 16 million instructions during a 16 ms read.

DMA does not remove the cost of the transfer. It still uses the bus, and long blocks can delay other devices. It is also unnecessary for a few bytes, where setting it up may take longer than the transfer.

For large transfers, DMA with interrupts is the best combination. Polling remains reasonable in simple systems, or where a device is almost always ready.

**Key points:** separates notification from data movement, how each works, disk example, bus contention, small vs large transfers, judgement.

## Trade-offs of memory-mapped I/O

Memory-mapped I/O gives each device register an address in the normal address space. The CPU can then control a device with ordinary read and write instructions. For example, it can start a disk read by writing the command, block number and destination to the disk controller's address.

This simplifies the processor, because no special I/O instructions are needed. Programmers can also use the same methods for memory and devices, and new devices can be added by giving them unused addresses.

There are costs. The addresses used cannot also refer to memory, which matters most when the address space is small. Device registers must not be cached, or the CPU may keep reading an old value. An incorrect memory access could also change a device by accident, so the operating system must control access.

These problems can be managed by marking the region as non-cacheable and protecting it. In a 32-bit or 64-bit system the lost addresses are usually a small part of the total, so the simplicity is normally worth it. A very small system may prefer a separate I/O address space.

**Key points:** definition, disk example, benefits to hardware and software, address space, caching and protection, judgement by system size.
