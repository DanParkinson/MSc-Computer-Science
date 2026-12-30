# Week 3 - Building a System

**Other files:** [Key takeaways](key_takeaways.md) · [Equations](equations.md) · [Example answers](example_answers.md) · [Quiz](quiz.md) · [Practice exam](../practice_exam.md)

## Contents

- **[Hard disk drives](#hard-disk-drives)**: [Access time](#disk-access-time) · [Ideal vs real](#ideal-vs-real-disk-performance) · [Improving performance](#ways-to-improve-disk-performance) · [Fragmentation](#fragmentation) · [Disk cache](#disk-cache) · [Dual actuators](#dual-actuator-drives)
- **[Solid state drives](#solid-state-drives)**: [SSD vs HDD](#ssd-vs-hdd) · [Limitations and wear](#ssd-limitations) · [Choosing storage](#choosing-storage)
- **[RAID](#raid)**: [Levels](#raid-levels) · [Choosing a level](#choosing-a-raid-level)
- **[Storage reliability](#storage-reliability)** · **[Remote storage](#remote-storage)**
- **[Bus performance](#bus-performance)**: [Bus transactions](#bus-transactions) · [Protocol overhead](#protocol-overhead) · [Choosing a block size](#choosing-a-block-size) · [Synchronous vs asynchronous](#synchronous-vs-asynchronous-buses)
- **[Bus architecture](#bus-architecture)**: [System vs dedicated bus](#system-bus-vs-dedicated-bus) · [Hierarchy and bridges](#bus-hierarchy-and-bridges) · [Concurrency](#bus-concurrency) · [Data buffering](#data-buffering)
- **[I/O servicing](#io-servicing)**: [Polling vs interrupts](#polling-vs-interrupts) · [DMA](#direct-memory-access-dma) · [Reading a disk](#example-reading-a-disk-sector) · [Controllers and adapters](#controllers-and-adapters)
- **[Bus standards](#bus-standards)**: [Comparison](#comparing-bus-standards) · [PCI and PCIe](#pci-and-pcie) · [USB](#usb) · [I2C](#i2c) · [CAN](#can-bus)
- **[Networks](#networks)**: [Wired vs wireless](#wired-vs-wireless) · [Ethernet and CSMA/CD](#ethernet-and-csmacd) · [Protocol overhead](#network-protocol-overhead) · [Packet size](#choosing-a-packet-size)
- **[Peripherals](#peripherals)**: [Novel interfaces](#novel-interfaces)
- **[Servers and hot-swapping](#servers-and-hot-swapping)**
- **[Motherboards](#motherboards)** · **[Storage background](#storage-background)**

For the address, data and control buses, see [Week 1](../week_1_discovering_computer_architecture/content.md#buses).

## Hard disk drives

A **hard disk drive (HDD)** stores data magnetically on spinning disks. It is cheap and holds a lot, but is slow to reach data because parts must move.

```text
Spindle     turns all the platters together
Platter     a disk coated with magnetic material, usually both sides used
Track       one ring on a platter
Sector      a small part of a track, e.g. 512 bytes. The smallest unit read or written
Head        reads and writes one surface
Armature    moves the heads in and out, normally all together
```

**Files use whole sectors.** A 300-byte file still takes a full 512-byte sector. The unused space is called **internal fragmentation**, and averages about half a sector per file. Large sectors therefore suit large files and waste space on small ones. The same file can take up different amounts of space on disks with different sector sizes.

### Disk access time

$$\text{Total time} = \text{seek time} + \text{rotational latency} + \text{transfer time}$$

| Term | Meaning | Depends on |
| --- | --- | --- |
| **Seek time** | Moving the head to the right track | Armature speed and distance |
| **Rotational period** | Time for one full turn | RPM |
| **Rotational latency** | Waiting for the sector to reach the head | RPM. Average = **half** a turn, worst = one full turn |
| **Transfer time** | Reading the data as it passes under the head | RPM, sectors per track, sector size |
| **Sustained transfer rate** | Speed once reading a long, continuous file | Same as transfer time |

| RPM | Turns per second | Rotational period | Average latency |
| --- | --- | --- | --- |
| 5,400 | 90 | 11.1 ms | 5.56 ms |
| 7,200 | 120 | 8.33 ms | 4.17 ms |
| 15,000 | 250 | 4 ms | 2 ms |

**Watch the wording:** Chapter 7 sometimes uses "rotational latency" for a full turn, which is the **worst case**. The practice exam asks for the **average**, which is half a turn. Chapter 7 also says a higher RPM cuts seek time. Strictly, it cuts rotational latency, not head movement.

**Small, scattered reads are slow** because moving parts take far longer than the transfer. Large, continuous reads are much more efficient. See [disk calculations](equations.md#disk-rotation-and-transfer-rate).

### Ideal vs real disk performance

| Reason real speed is lower | Effect |
| --- | --- |
| **Seek and rotational delay** | Little or no data is transferred while the disk moves into position |
| **Fragmentation** | These delays repeat for each separate piece of a file |
| **Zoned bit recording** | Outer tracks hold more sectors, so they transfer faster than inner ones. One figure cannot describe the whole disk |
| **Overheads** | Error checking, sector gaps, the controller and the bus all take time |
| **Competing requests** | The head keeps moving between different files |

Performance can also **beat** the calculation if data is already in the disk's cache.

### Ways to improve disk performance

| Change | Helps | Trade-off |
| --- | --- | --- |
| Higher RPM | Latency and transfer rate | More power, and may shorten drive life |
| Higher storage density | Transfer rate and capacity | Needs very precise parts |
| Defragmentation | Seek and rotation on fragmented files | Takes time. Not useful for access time on SSDs |
| Disk cache | Repeated and interrupted reads | Limited size. Does not speed up the first access |
| Several disks (RAID) | Throughput and requests per second | More cost, and more disks that can fail |
| Dual actuators | Throughput and requests per second | More power and complexity |

### Fragmentation

A **contiguous** file has its sectors next to each other, in order. A **fragmented** file is spread around the disk.

| | Contiguous | Fragmented |
| --- | --- | --- |
| Head movement | Usually one seek | Up to one seek per fragment |
| Speed | Fast | Slow |
| Timing | Predictable | Varies |
| Bus use | Long, efficient transfers | Short, inefficient transfers |

**Defragmentation** rewrites files so that their sectors are together. In the chapter's example, one break in a file doubles the worst-case read from about 13 ms to 26 ms.

### Disk cache

A **disk cache** is memory inside the drive.

- **Helps:** reading the same file again, stopping and resuming, or switching between files.
- **Reading ahead** loads the rest of a file before it is requested. This wastes power if it is not needed.
- **Limit:** the first access still needs the disk to move, and old data is replaced when the cache fills.

### Dual-actuator drives

Disks keep getting larger, but one set of heads can handle only so many requests. **Performance per terabyte therefore falls.** A **dual-actuator** drive has two sets of heads that move independently.

- **Benefit:** two requests can be served at once. Makers claim about twice the sequential throughput. For example, Seagate's 18 TB drive reaches [up to 554 MB/s](https://www.tomshardware.com/news/seagate-launches-2nd-gen-dual-actuator-hdds-18-tb).
- **Limit:** a single small request is no faster, because it still waits for one seek and rotation. Random access is still far slower than an SSD.
- **Software:** some models [appear as two separate drives](https://www.storagereview.com/news/seagate-exos-2x18), so work must be shared between them.
- **Why now:** the idea is old, but data centres now need large, cheap storage that is fast enough to use.

## Solid state drives

A **solid state drive (SSD)** stores data in **flash memory**, with no moving parts. A controller makes it look like an ordinary disk to the operating system.

| Part | Job |
| --- | --- |
| **Interface** | Connects to the computer, for example by PCIe |
| **Controller** | Turns disk requests into memory accesses |
| **Addressing** | Selects the right flash chip |
| **Buffer or cache** | Matches speeds and groups writes |
| **Error correction** | Detects and corrects wrong bits |
| **Flash memory** | Holds the data |

**How flash works:** each cell traps electrons on an insulated **floating gate**, where they stay without power. Trapped electrons mean 0, and none mean 1.

| Type | Access | Used for |
| --- | --- | --- |
| **NOR flash** | Fast random access to single bytes | Start-up code |
| **NAND flash** | Blocks. Higher density and faster writes | SSDs, USB sticks, memory cards |

### SSD vs HDD

| | SSD | HDD |
| --- | --- | --- |
| Random access time | About 0.1 ms | 4-10 ms |
| Requests per second (**IOPS**) | Read 45,000, write 15,000 | 300 |
| Throughput | Read 200+ MB/s, write 100+ MB/s | Up to 80 MB/s |
| Effect of fragmentation | Small for reads | Large |
| Moving parts | None, so quiet and resists shock | Yes, so can fail mechanically |
| Power | Low | Higher |
| Wear | Limited number of writes | No write limit of this kind |
| Cost per byte | Higher | Lower |
| Capacity per drive | Lower | Higher |

The speeds are Stallings's 2012 figures. **Modern drives are much faster, but the pattern is the same.**

### SSD limitations

**1. Slower writes as the drive fills.** Flash is written in pages (about 4 KB), but erased only in whole blocks (about 512 KB, or 128 pages). Changing one page may mean:

1. Copy the block into a buffer and change the page.
2. Erase the whole block.
3. Write the whole block back.

**2. Memory wear.** Each cell survives a limited number of writes. Reading is effectively unlimited. The lecture mentions wear from reading as well, but Chapter 7 says it is writes that matter.

| Solution | How it helps | Trade-off |
| --- | --- | --- |
| **Wear-levelling** | Spreads writes evenly across the drive | Needs a more complex controller. Static files must sometimes be moved too |
| **Over-provisioning** | Keeps spare space for writes | Less usable capacity |
| **TRIM** | The operating system says which data is no longer needed, so it can be erased early | Needs system support |
| **Write cache** | Groups and delays writes | Data may be lost if power fails |
| **Bad-block management** | Stops using worn blocks | Uses spare capacity |

**Is wear a real problem?** Rarely for ordinary users. A drive rated for 300 TB of writes lasts about 82 years at 10 GB a day. It matters more for busy servers. See [SSD lifetime](equations.md#ssd-lifetime).

### Choosing storage

| Need | Suitable choice | Why |
| --- | --- | --- |
| Operating system and applications | SSD | Many small reads |
| Database with many requests | SSD, often with RAID | High IOPS, low latency |
| Large archive or backup | HDD or tape | Lowest cost per byte |
| Video streaming to many users | SSD | Heavy reading, few writes |
| Large mixed workload | SSD for active data, HDD for the rest | Balances speed and cost |

**Compare drives on:** capacity, cost per terabyte, sustained read and write speed, IOPS, write endurance, power and reliability. A higher price does not always mean better performance.

## RAID

**RAID** (redundant array of independent disks) combines several drives so that they appear as one. It can improve speed, reliability or both.

| Technique | Meaning | Gives |
| --- | --- | --- |
| **Striping** | Data is split across several disks | Speed |
| **Mirroring** | Every disk has an identical copy | Reliability and faster reads |
| **Parity** | Extra data that can rebuild a lost disk | Reliability with fewer extra disks |

### RAID levels

$N$ is the number of disks needed for the data alone.

| Level | Method | Disks | Survives | Strength | Weakness |
| --- | --- | --- | --- | --- | --- |
| **0** | Striping only | $N$ | No failures | Fast, all space usable | One failure loses the array |
| **1** | Mirroring | $2N$ | One disk in each pair | Simple recovery, fast reads, no parity work | Half the space is used for copies |
| 2 | Hamming code | $N + m$ | One | Corrects errors immediately | Costly, not used in practice |
| 3 | Tiny strips, one parity disk | $N + 1$ | One | Very high transfer rate | One request at a time |
| 4 | Large strips, one parity disk | $N + 1$ | One | Many reads at once | Parity disk is a write bottleneck |
| **5** | Large strips, parity spread over all disks | $N + 1$ | One | Good reads, efficient use of space | Slow small writes and rebuilds |
| **6** | Two parity blocks, spread out | $N + 2$ | Two | Highest availability | Slowest writes |

Levels **0, 1, 5 and 6** matter most. $m$ grows with the logarithm of $N$.

```text
RAID 0            RAID 1            RAID 5                RAID 6
D0  D1  D2  D3    D0  D0  D1  D1    D0  D1  D2  P         D0  D1  P   Q
D4  D5  D6  D7    D2  D2  D3  D3    D3  D4  P   D5        D2  P   Q   D3
Fast, no safety   Two copies        Parity moves          Two parities
```

**RAID 4 vs RAID 5:** both use one disk's worth of parity. RAID 5 spreads it over every disk, which removes the parity disk bottleneck.

**Write penalty:** a small write in RAID 4 or 5 needs **two reads and two writes**: the old data and old parity, then the new data and new parity. RAID 6 must update two parity blocks. RAID 1 only writes both copies, which can happen at the same time.

**Large or small requests?** Small strips let one large request use every disk at once, giving high throughput. Large strips let separate small requests use different disks, giving more requests per second.

### Choosing a RAID level

| Priority | Choice | Trade-off |
| --- | --- | --- |
| Speed only, data can be replaced | RAID 0 | Any failure loses everything |
| Critical data with frequent small writes | RAID 1 | Highest storage cost |
| Mostly reads, good value | RAID 5 | Slow small writes, and at risk during a rebuild |
| Very high availability, large arrays | RAID 6 | Slowest writes |

**RAID is not a backup.** Deleted or corrupted files are changed on every copy. A separate backup is still needed.

## Storage reliability

| Problem | Response |
| --- | --- |
| Wrong bits | Error-correcting code stored with the data |
| Drive failure | RAID, or restore from a backup |
| Deleted or corrupted files | Backup |
| SSD wear | Wear-levelling and monitoring remaining life |

**RAID or backup?** RAID keeps a system running through a drive failure. A backup is cheaper but takes time to restore, and recent changes may be lost. The choice depends on how long the system can be down.

## Remote storage

**Remote** or **cloud storage** keeps files on a server reached through a network. It can look like a local drive to the user. See [cloud computing](../week_6_computer_networks/content.md#cloud-computing).

| Benefits | Drawbacks |
| --- | --- |
| Capacity can grow or shrink quickly | Adds **server latency** and depends on the network |
| Provider handles backup and failures | Ongoing fees |
| Often cheaper than running your own servers | Less control over privacy and security |

**Works well for** small files and **streaming**, where data is used as it arrives. **Works less well for** large files on slow networks, or work that needs very low latency.

## Bus performance

A **bus** is a shared set of wires that connects several devices. Its maximum speed is its **raw bandwidth**. Real transfers are slower, because some cycles are spent managing the bus.

### Bus transactions

A **transaction** is one complete data transfer, from start to finish.

- **Bus master:** the device in control. Usually the CPU, but an I/O device can take over.
- **Bus slave:** the device that responds, such as memory.
- **Bus arbitration:** deciding which device may be master next.
- **Turnaround:** releasing the bus so that another device can use it.
- **Broadcast or multicast:** sending to several devices at once.

**Example:** an I/O device reads memory (lecture):

```text
BUS REQ | BUS ACK | ROW | COL | READ ... READ | BUS REL
|--------- overhead ----------|--- payload ---|overhead|
      4 cycles                    n cycles      1 cycle
```

### Protocol overhead

The **payload** is the useful data. **Protocol overhead** is every other cycle, such as arbitration, addressing and turnaround.

$$\text{Efficiency} = \frac{\text{payload cycles}}{\text{payload cycles} + \text{overhead cycles}}$$

With 5 cycles of overhead:

| Payload cycles | 1 | 2 | 4 | 10 | 100 |
| --- | --- | --- | --- | --- | --- |
| **Efficiency** | 17% | 29% | 44% | 67% | 95% |

**Why it matters:** the overhead is paid once per transaction, so larger blocks spread it over more data. Efficiency never reaches 100%, because there is always some overhead. See [bus efficiency](equations.md#bus-efficiency-and-transfer-rate).

### Choosing a block size

| | Small blocks | Large blocks |
| --- | --- | --- |
| Efficiency | Low | High |
| Wait for other devices | Short | Long |
| Wasted data | Little | May send data that is not needed |
| Best for | Keyboards, sensors, urgent events | Disks, video, file transfers |

- **Service latency** is the time a device waits for its turn on the bus.
- **The trade-off is throughput against latency and fairness.** Audio, for example, needs a small but regular share of the bus. One very long transfer could make it stutter.
- **Diminishing returns:** on PCI, going from 1 to 32 words raises efficiency from 14% to 84%. Doubling again to 64 only reaches 91%, but holds the bus for nearly twice as long.

### Synchronous vs asynchronous buses

| | Synchronous | Asynchronous |
| --- | --- | --- |
| Timing | All devices follow one clock | Devices signal each other when ready (**handshaking**) |
| Strength | Simple and fast | Copes well with devices of different speeds |
| Weakness | Devices must keep to the clock. Harder over long wires | Each handshake adds delay |

In the module's example, the synchronous bus reaches 24.24 MB/s and the asynchronous bus 14.04 MB/s. See [bus timing](equations.md#synchronous-and-asynchronous-bus-timing).

## Bus architecture

**Limitation:** one shared system bus carries one transaction at a time. CPU, memory and I/O traffic all compete for it, which adds to the [von Neumann bottleneck](../week_1_discovering_computer_architecture/content.md#von-neumann-bottleneck).

### System bus vs dedicated bus

| | System bus | Dedicated bus |
| --- | --- | --- |
| Connects | Many devices | Specific devices, such as CPU and GPU |
| Bandwidth | Shared | Not shared with the system bus |
| Strength | Cheap, flexible, easy to add devices | Fast and predictable, with no competition |
| Weakness | Contention grows as devices are added | Extra wiring and cost. Serves few devices |
| Scalability | Limited by total bandwidth | Limited by the number of connections |

The system bus is also called the **host**, **main**, **local**, **memory** or **front-side** bus.

A **point-to-point** connection joins exactly two devices, so it is not strictly a bus.

### Bus hierarchy and bridges

A **bus hierarchy** arranges buses in levels. A **bus bridge** joins two buses, even if they use different speeds or protocols.

```text
GPU ==dedicated bus== CPU    Memory
                       |       |
        ---------------+-------+-------+----------------  system bus
                                       |
                                  Bus bridge
                                       |
        -------+---------------+-------+-------+--------  auxiliary bus
               |               |               |
             Disk            Disk           Network
```

- **Separation:** devices on the auxiliary (secondary) bus can talk to each other without using the system bus.
- **Cooperation:** the CPU can still reach them through the bridge.
- **Flexibility:** the CPU does not need to support every bus standard.
- **Cost:** extra hardware, and a delay when crossing the bridge.

### Bus concurrency

**Concurrency** means several buses transfer data at the same time. In the best case, their bandwidths add together.

**Example, a file server (lecture):**

| | One shared bus | Two bridged I/O buses |
| --- | --- | --- |
| I/O traffic | Competes with the CPU | Has its own 400 MB/s buses |
| File server capacity | 50 MB/s | 796 MB/s |
| System bus left for the CPU | 50 MB/s | 96 MB/s |

See [file server calculation](equations.md#bus-concurrency-file-server).

**Limits:**

- **The total is a best case.** Every bus must be busy at once, which is rare.
- **Crossing a bridge uses both buses,** so neither can do anything else during that transfer.
- **The slowest part sets the speed.** A 400 MB/s bus needs two 200 MB/s disks to fill it.
- **A saturated bus gains nothing** from more devices. Another bus is needed.

### Data buffering

A **producer** sends data and a **consumer** receives it. They often work at different speeds.

| Situation | Effect |
| --- | --- |
| Producer faster | Data must wait in a **buffer** (temporary storage) |
| Consumer faster | The consumer sits idle |

A buffer in a bridge lets a fast device finish its transfer without stalling. The data is then passed on at the slower speed.

**Limit:** buffers smooth out short bursts. If the producer is faster all the time, the buffer fills and the producer must wait.

## I/O servicing

**I/O servicing** means giving devices the attention and data they need in time.

Device registers usually appear as memory addresses. See [memory-mapped I/O](../week_2_making_memories/content.md#memory-mapped-io). Bryant calls each of these addresses an **I/O port**.

### Polling vs interrupts

| | Polling | Interrupts |
| --- | --- | --- |
| How it works | The CPU repeatedly reads the device's status register | The device signals the CPU when something happens |
| Strength | Simple, with predictable timing | No CPU time wasted on checking |
| Weakness | Wastes CPU time. Events wait until the next check | Each one stops the running program, which has a cost |
| Best for | Simple systems, or events that are nearly always ready | Rare or unpredictable events, such as key presses |

### Direct memory access (DMA)

| | CPU-driven transfer | DMA |
| --- | --- | --- |
| Who moves the data | The CPU moves each item | The device becomes bus master and moves it |
| CPU work | High | Only at the start and end |
| Best for | Small transfers | Large blocks, such as disks and audio |

**Why it helps:** DMA uses large, efficient blocks. The CPU can keep working from its cache at the same time.

**Limits:**

- It still uses the bus, so the CPU may have to wait for memory.
- Long transfers delay other devices, so important ones need a guaranteed share.
- Memory changed by DMA can leave old values in cache. See [cache coherency](../week_2_making_memories/content.md#cache-coherency).

### Example: reading a disk sector

1. **Request:** the CPU writes three values to the disk controller's address: the read command, the block number, and where in memory to put the data.
2. **Transfer:** the CPU does other work while the controller reads the sector and sends it to memory using DMA.
3. **Finish:** the controller sends an interrupt. The CPU briefly runs an operating system routine, then returns to its program.

**Why not wait?** A disk read may take 16 ms. A 1 GHz CPU could run about 16 million instructions in that time.

This one example uses all three ideas: memory-mapped I/O to give the command, DMA to move the data and an interrupt to report the end.

### Controllers and adapters

| Component | Job |
| --- | --- |
| **USB controller** | Connects USB devices to the I/O bus |
| **Graphics adapter** | Draws the pixels on the screen for the CPU |
| **Host bus adapter** | Connects disks using SCSI or SATA |
| **Network adapter** | Connects to a network, often through an expansion slot |

System and memory buses are designed for a particular CPU. An **I/O bus** is slower, but works with any CPU and many manufacturers' devices.

## Bus standards

A **bus standard** defines a bus's electrical signals and protocol, so products from different manufacturers work together.

- **Open standard:** encourages compatibility and competition.
- **Proprietary standard:** controlled by its owner.
- **Legacy standard:** old, but still supported so that older devices work. Example: VESA, replaced by PCI.

### Comparing bus standards

| Standard | Maximum rate | Best for | Main feature |
| --- | --- | --- | --- |
| **PCI** | 132 MB/s (original) | Internal cards | Shared bus |
| **PCIe** | 16 GB/s | Fast internal devices | Point-to-point links |
| **USB** | 12 Mbit/s (1.0) to 10 Gbit/s (3.1) | External devices | Plug-and-play, supplies power |
| **Thunderbolt 4** | 5 GB/s | Fast external devices | Up to 6 devices per port |
| **FireWire 400** | 49 MB/s | Video, storage | Up to 63 devices |
| **IDE/PATA** | 100 MB/s | Older disks | Early disk standard |
| **SATA** | 600 MB/s | Disks in ordinary computers | Hot-swappable |
| **SCSI** | 2400 MB/s | High-performance, resilient disks | Many drives per adapter, used with RAID |
| **I2C** | Low | Chips inside a device | Two wires, very cheap |
| **CAN** | Low | Vehicles, factories | Resists electrical noise |

Rates come from the module readings and are maximums. Newer versions may be faster.

**General-purpose and embedded needs differ:**

| | General-purpose (PCI, USB) | Embedded and industrial (I2C, CAN) |
| --- | --- | --- |
| Priority | Speed and convenience | Low cost, reliability, few wires |
| Environment | Office or home | Electrical noise, heat, vibration |
| Typical data | Files, video, graphics | Small sensor readings and commands |

### PCI and PCIe

**Original PCI:** 33 MHz, 32 bits wide, giving a raw bandwidth of 132 million bytes/s.

- **Overhead:** 5 cycles for arbitration and 1 for turnaround.
- **Address-data bus:** the same 32 wires carry the address and then the data. This **multiplexing** saves wires but takes turns.

| Words per transaction | 1 | 4 | 8 | 16 | 32 | 64 |
| --- | --- | --- | --- | --- | --- | --- |
| Clock cycles | 7 | 10 | 14 | 22 | 38 | 70 |
| Efficiency | 14% | 40% | 57% | 73% | 84% | 91% |

**PCIe (PCI Express)** replaced the shared bus with fast serial links joined by switches. Devices no longer compete for one set of wires, so it is much faster.

### USB

**Universal Serial Bus** is designed for external devices.

- **Plug-and-play:** devices can be connected while the computer is running. Hardware and operating system must both support this.
- **Power:** small devices need no separate power supply.
- **Ports and hubs:** a **port** is a connector on the computer. A **hub** turns one port into several. Up to 127 devices can be connected.
- **Backward compatible:** older devices work, but at their own lower speed.

**Packet overhead in USB 1.0:** at least 35 bits per packet.

| SYNC (start) | Packet ID | CRC (error check) | End of packet |
| --- | --- | --- | --- |
| 8 bits | 8 bits | 16 bits | 3 bits |

Sending 1 byte is under 20% efficient, but a full packet is over 99%. See [USB packet efficiency](equations.md#usb-packet-efficiency).

**Bit-stuffing:** USB has no separate clock wire, so the receiver recovers the timing from changes in the data. After 6 identical bits, an extra bit is added to force a change. This can add up to 1/6 to the payload and causes **jitter**, meaning varying transfer times.

### I2C

**Inter-Integrated Circuit** connects chips inside a device, such as a sensor, keypad and display in a heating controller.

- **Two wires:** **SCL** carries the clock and **SDA** carries the data, one bit at a time.
- **No central controller:** any suitable device can become master.
- **Back-off-and-retry:** a device waits until SDA is free, then starts sending. If SDA does not match what it sent, another master is active, so it stops and tries later.
- **Trade-off:** very cheap and simple, but slow. Two masters should not use the same slave without coordination.

Chapter 6 calls it "Inter-Integrated **Chip**". The usual name is "Circuit".

### CAN bus

**Controller Area Network** was designed for cars. One two-wire bus replaces a complex bundle of separate wires.

**Differential signalling:** the two wires carry opposite versions of the signal. Noise affects both almost equally, so taking the difference cancels most of it.

- **Benefit:** reliable near engines and heavy machinery.
- **Cost:** two wires for one signal.

## Networks

A computer joins a network through a **network interface**, which is a chip on the motherboard or a plug-in device.

### Wired vs wireless

| | Ethernet (wired) | WiFi | Bluetooth |
| --- | --- | --- | --- |
| Range | Cable length | Tens of metres | Usually a few metres |
| Speed | 10 Mbit/s to several Gbit/s | High | Low, about 2-24 Mbit/s |
| Power use | Not usually a concern | Higher | Low |
| Strength | Fast and reliable | Mobile, no cables | Suits battery-powered devices |
| Weakness | Needs cabling, fixed position | Interference, signals can be intercepted | Low speed, falls with distance |
| Best for | Servers, desktops | Laptops, phones, shared printers | Keyboards, mice, wearables |

**Wireless errors reduce speed.** Damaged data must be sent again, which wastes bandwidth. A slower but more reliable rate can deliver more useful data.

### Ethernet and CSMA/CD

In its simplest form, **Ethernet** connects many devices to one shared cable, much like a bus. No device is in charge, so they use **CSMA/CD** to share it.

| Part | Meaning |
| --- | --- |
| **Carrier sense** | Check whether the cable is already in use |
| **Multiple access** | If it is free, any device may start sending |
| **Collision detection** | Compare the signal on the cable with what was sent. A difference means another device is also sending |

```text
Want to send --> Is the cable busy? --yes--> wait, then check again
                        | no
                        v
                  Start sending --> Collision? --no--> finish
                        ^                | yes
                        |                v
                        +--- wait a RANDOM time, after stopping
```

**Why random?** If both devices waited for the same time, they would collide again. This is called **back-off-and-retry**. [I2C](#i2c) uses a similar idea.

**Why collisions still happen:** two devices can check at the same moment, both find the cable free, and both start.

| Traffic | Result |
| --- | --- |
| Few devices, little data | Collisions are rare, so waiting time is close to zero |
| Many busy devices | Collisions rise sharply. Bandwidth is wasted on retries and the network **saturates** |

**Main limitation:** CSMA/CD is **non-deterministic**. There is no guaranteed maximum wait, so standard Ethernet may be unsuitable for safety-critical systems.

| Solution | How it helps | Trade-off |
| --- | --- | --- |
| [Bridges](../week_6_computer_networks/content.md#bridges) | Split the network into parts, so fewer devices compete and parts can work at once | Extra hardware. Less benefit if most traffic crosses the bridge |
| **ATM** (reserved time slots) | Each device has a guaranteed share, giving predictable **quality of service** | Unused slots waste bandwidth. Less common |
| **Faster cable standard** | Each transfer finishes sooner | Cost. Collisions are still possible |

Modern Ethernet normally uses **switches**, which give each device its own link and avoid these collisions. The module teaches the shared cable version, so use that unless the question says otherwise.

### Network protocol overhead

Data is sent in **packets**. The **payload** is the useful data. The **header** and error check are overhead.

$$\text{Efficiency} = \frac{\text{payload size}}{\text{packet size}}$$

**Ethernet frame (Type II):**

```text
| Destination | Source  | Control |       Payload       | CRC check |
|   6 bytes   | 6 bytes | 2 bytes |  46 to 1500 bytes   |  4 bytes  |
```

The overhead is **18 bytes**, so efficiency ranges from 72% to 98.8%. See [packet efficiency](equations.md#network-packet-efficiency).

### Choosing a packet size

| | Small packets | Large packets |
| --- | --- | --- |
| Efficiency | Low | High |
| Delay for other devices | Short | Long |
| Start of processing | Early | Only when the whole packet has arrived and been checked |
| Best for | Games, voice, control | File transfers, backups |

On a 10 Mbit/s network, going above about 500 bytes adds little speed but much more delay. Chapter 8 suggests **500-1000 bytes** when bandwidth matters most and **up to 500** when delay matters most.

This is the same trade-off as [choosing a block size](#choosing-a-block-size) on a bus. **Quality of service depends on both bandwidth and latency.**

## Peripherals

A **peripheral** is a device connected to a computer to extend what it can do. Many are both input and output, such as a touchscreen or a game controller that vibrates.

| Device | Type | Typical connection | Data rate |
| --- | --- | --- | --- |
| Keyboard, mouse, touchpad | Input | USB, Bluetooth | Very low |
| Microphone | Input | USB, Bluetooth | 24-96 KB/s |
| Camera | Input | USB, Bluetooth, WiFi | 10 KB/s to 10 MB/s |
| Audio output | Output | PCI, USB, Bluetooth | Low to medium |
| Printer | Output | USB, Bluetooth, WiFi, Ethernet | Large files, but not urgent |
| Display | Output | VGA, DVI, HDMI | Very high |

**Choosing an interface:** match it to the data rate, distance, power, mobility and response time needed. A keyboard sends only about 20 bytes a second, so Bluetooth is enough. A display can need over 100 MB/s, so it needs a special connection such as HDMI.

**Reducing the load on the CPU:**

- **GPU:** creates images using dedicated hardware, often with its own fast connection.
- **Audio processor (DSP):** handles sound.
- **Compression:** MP3 makes audio about 10 to 20 times smaller. PDF avoids storing every dot on a page.
- **Print spooler:** queues print jobs so programs do not have to wait.

### Novel interfaces

| Interface | What it does | Example use |
| --- | --- | --- |
| **Haptics** | Uses touch, including vibration or pressure feedback | Games, training |
| **Dataglove** | Tracks hand and finger movement | Virtual reality |
| **Video tracking** | Cameras follow the body or gestures | Touch-free control |
| **Voice** | Speech used for commands or dictation | Hands-free use |
| **Biometrics** | Identifies a person, such as by fingerprint or face | Signing in |

- **Benefits:** more natural control, and more options for people who cannot use a keyboard or mouse.
- **Drawbacks:** cost, recognition errors, privacy, tiring to use, and high processing needs.
- **Response time is critical.** Delay (**lag**) breaks the feeling of direct control, especially in virtual reality.

## Servers and hot-swapping

A **server** provides computing to many users at once.

- **Rack-mount:** many boards, disks and power units fitted in a standard frame. This makes a system easier to expand and maintain.
- **Hot-swapping:** replacing a part without switching the system off. USB and SATA allow it, but many buses do not.
- **Fault tolerance:** a spare part can take over when another fails, often within seconds.

**Trade-off:** spare parts and hot-swap hardware cost more. This is worthwhile when downtime is expensive, but rarely needed in a home computer.

## Motherboards

The **motherboard** is the main circuit board. It holds the CPU, memory, bus connections and ports.

**Limitation:** high-frequency signals weaken as wires get longer (**attenuation**). A 3.8 GHz CPU cannot send signals at that speed across a whole board.

| Solution | Trade-off |
| --- | --- |
| Run each bus at its own lower frequency | Slower than the CPU, so caches and buffers are needed |
| Place fast parts close together | Limits the layout |
| Reduce wires by multiplexing | Takes more cycles |

## Storage background

- **Magnetic tape** must be wound to the right place, so access is slow, but transfer can then be fast. It is still used for backups and archives because it is cheap and robust.
- **Drums, then disks** let the head jump straight to a track, which cut access time.
- **SSDs** removed the moving parts altogether.
- **Hybrid drives (SSHD)** combine a large disk with a small amount of flash.
