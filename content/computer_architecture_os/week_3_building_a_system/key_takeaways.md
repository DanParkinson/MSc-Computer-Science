# Week 3 - Key Takeaways

The short version for quick revision. Follow the links for detail.

## Lesson 1: Building the System

### Module takeaways

- **System vs dedicated buses:** a system bus is shared, cheap and flexible, but devices compete for it. A dedicated bus is faster and more predictable, but costs more. [More](content.md#system-bus-vs-dedicated-bus)
- **Concurrency:** bus bridges create separate buses that can work at the same time, which adds bandwidth and reduces competition. [More](content.md#bus-concurrency)
- **Buffering:** temporary storage lets a fast sender and a slow receiver work together without stalling. [More](content.md#data-buffering)
- **Industry standards:** PCI suits internal cards, USB external devices, I2C cheap links between chips, and CAN noisy places such as vehicles. [More](content.md#comparing-bus-standards)
- **I/O communication:** controllers and adapters connect devices to the I/O bus. The CPU usually controls them through memory-mapped addresses. [More](content.md#controllers-and-adapters)
- **Servers:** rack-mounted parts are easy to expand, and hot-swapping replaces failed parts without switching off. [More](content.md#servers-and-hot-swapping)
- **Hardware and software together:** the CPU starts a transfer, DMA moves the data, and an interrupt tells the operating system it has finished. [More](content.md#example-reading-a-disk-sector)

### Also know

- **Bus efficiency:** data cycles ÷ (data cycles + overhead cycles). Real rate = raw bandwidth × efficiency. [More](equations.md#bus-efficiency-and-transfer-rate)
- **Block size trade-off:** larger blocks are more efficient, but make other devices wait longer. [More](content.md#choosing-a-block-size)
- **Polling vs interrupts:** polling wastes CPU time on checking, while an interrupt signals only when needed. [More](content.md#polling-vs-interrupts)
- **Overlapping steps:** when bus and memory work at the same time, use the longer time, not the sum. [More](equations.md#overlapping-bus-and-memory-access)

## Lesson 2: Storage Technologies

### Module takeaways

- **Evolution of storage:** tape must be wound to the data, disks let the head jump to a track, and SSDs have no moving parts. Each step cut access time. [More](content.md#storage-background)
- **SSD vs HDD:** SSDs are much faster for random access and resist shock. HDDs cost less per byte and hold more. [More](content.md#ssd-vs-hdd)
- **SSD limitations:** cells wear out after many writes, and writes slow down as the drive fills. Wear-levelling, spare space and TRIM reduce this. [More](content.md#ssd-limitations)
- **Fragmentation:** a file spread around a disk needs extra seeks and rotations. Defragmentation and disk caches help. [More](content.md#fragmentation)
- **RAID:** striping gives speed, while mirroring and parity give protection. RAID 0 has no protection, 1 mirrors, 5 survives one failure and 6 survives two. [More](content.md#raid-levels)
- **Dual-actuator HDDs:** two independent sets of heads roughly double throughput, but a single request is no faster. [More](content.md#dual-actuator-drives)
- **Remote storage:** easy to expand and managed by a provider, but depends on the network. [More](content.md#remote-storage)

### Also know

- **Disk read time:** seek + rotational latency + transfer time. [More](equations.md#disk-read-time)
- **Rotational latency:** average is half a turn, worst case is a full turn. [More](content.md#disk-access-time)
- **Disk transfer rate:** sectors per track × bytes per sector × turns per second. [More](equations.md#disk-rotation-and-transfer-rate)
- **RAID write penalty:** a small RAID 5 write needs two reads and two writes. [More](content.md#raid-levels)
- **RAID is not a backup:** it does not protect against deleted or corrupted files. [More](content.md#choosing-a-raid-level)

## Lesson 3: Peripherals and Interfaces

### Module takeaways

- **Everyday peripherals:** input devices usually need very little bandwidth, while displays need a great deal. Match the connection to the device. [More](content.md#peripherals)
- **Emerging interfaces:** haptics, gesture tracking, voice and virtual reality allow more natural control, but need fast response and more processing. [More](content.md#novel-interfaces)
- **Wired vs wireless:** Ethernet is fast and reliable, WiFi gives mobility, and Bluetooth saves power over short distances. [More](content.md#wired-vs-wireless)
- **Protocol overhead:** headers and error checks reduce useful bandwidth. Ethernet is between 72% and 98.8% efficient. [More](content.md#network-protocol-overhead)
- **System experience:** users notice delay as well as speed, so quality of service depends on both bandwidth and latency. [More](content.md#choosing-a-packet-size)

### Also know

- **CSMA/CD:** check the cable, send, detect collisions, then wait a random time and retry. [More](content.md#ethernet-and-csmacd)
- **Ethernet limitation:** collisions rise sharply with many busy devices, and there is no guaranteed maximum wait. [More](content.md#ethernet-and-csmacd)
- **Transmission delay:** packet size in bits ÷ raw rate. Include the overhead. [More](equations.md#transmission-delay)
- **Internal fragmentation:** unused space in a file's last sector. [More](content.md#hard-disk-drives)
