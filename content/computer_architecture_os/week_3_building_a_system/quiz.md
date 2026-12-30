# Week 3 - Quiz Questions

Questions set by the module, with the correct answers only.

## Bus Performance and Efficiency Calculations (3.2.2)

### Why is raw bus bandwidth never fully achieved in practice?

Overhead from control signals, arbitration delays and protocol management reduces usable bandwidth.

### Why are large data blocks not always ideal, even though they can give higher transfer rates?

They increase latency and may transfer unnecessary data.

### A 32-bit bus runs at 200 MHz with 5 cycles of protocol overhead. What are the transfer rate for single transactions and the efficiency for 16-byte blocks?

133 MB/s and 44%. [Working](equations.md#bus-efficiency-and-transfer-rate)

### A 64-bit bus runs at 100 MHz with 4 cycles of protocol overhead. What are the transfer rate for a single transaction and the efficiency for a 32-byte block?

160 MB/s and 50%. [Working](equations.md#bus-efficiency-and-transfer-rate)

## Disk Performance Concepts (3.3.2)

### A hard disk records data on the surface of a [A]. The [B] is a rotating disk. Each disk is divided into tracks, which are divided into [C]. What are A, B and C?

A: magnetic material. B: platter. C: sectors.

### What does RPM represent in a disk system, and why does it matter?

It is the rotational speed of the disk. A higher RPM brings sectors under the read head sooner, which improves access speed.

### Why might a file contain fewer bytes than the disk space it occupies?

Disks allocate entire sectors to files, so even small files use full sectors and leave unused space.

### A disk rotates at 7,200 RPM. What is the worst-case time for a sector to rotate into position?

8.3 milliseconds (60 / 7,200, one full turn).

## Peripherals and Interfaces (3.4.3)

### Which part of the computer does the program counter belong to?

The CPU.

### Which part does RAM belong to?

Memory.

### Where is the program stored?

In memory.

### Which part does the mouse belong to?

Peripherals, as an input.

### True or false: the instruction register contains the instruction to be executed.

True.

## Week 3 Review (3.6)

### A disk rotates at 7,200 RPM and has an average seek time of 2 ms. What are the worst-case and average access times?

Worst case 10.3 ms (8.3 + 2). Average 5.15 ms (half of the worst case). [See the note on this method](equations.md#two-ways-to-find-average-access-time).

### A disk rotates at 7,200 RPM with 100 sectors per track of 2,048 bytes. What is the sustained transfer rate?

24.58 MB/s (100 × 2,048 × 120).

### How do bus protocols affect the data-carrying capacity of a bus?

They use some clock cycles for control, such as setup and acknowledgements, which reduces the effective throughput.

### Why are shorter data blocks sometimes preferred on a shared bus?

They let devices take turns more often, which improves fairness and response for time-sensitive devices.

### How does a higher RPM improve disk access?

It reduces rotational latency, so data reaches the read/write head sooner.

### How does rotational speed affect seek and read times?

A higher speed lowers rotational latency, which reduces the average time to access data.

### How does sector size affect the disk space used by a file?

Larger sectors can make small files occupy more space than they need.

### What is internal fragmentation in file storage?

A file does not completely fill its last sector, so the remaining space is wasted.

### Can two files with the same number of bytes occupy different amounts of disk space?

Yes. Disks with different sector sizes or levels of fragmentation may use different amounts of space.

### A synchronous bus has a 50 ns clock cycle and makes one transfer per cycle. How many transfers occur each second?

20 million (1 / 50 ns).
