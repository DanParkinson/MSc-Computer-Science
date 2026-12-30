# Week 5 - Key Takeaways

The short version for quick revision. Follow the links for detail.

## Lesson 1: Operating Systems - Going Deeper

### Module takeaways

- **Memory management:** the operating system gives memory to programs and takes it back. Static allocation is fixed at the start, while dynamic allocation changes as the program runs. [More](content.md#memory-allocation)
- **Virtual memory and paging:** pages move between disk and RAM, so memory appears larger. The cost is a long delay when a page must come from disk. [More](content.md#virtual-memory)
- **Access control:** each process can use only its own memory. This stops faults and harmful programs from spreading. [More](content.md#memory-protection)
- **Inter-process communication:** pipes, message queues and shared memory let processes exchange data safely. [More](content.md#inter-process-communication-ipc)
- **Privileges:** user programs have limited rights and must ask the kernel for protected resources. [More](content.md#privilege-levels)
- **Overall coordination:** the OS keeps processes apart for safety, but lets them share data in controlled ways. [More](content.md#choosing-an-ipc-method)

### Also know

- **Page fault:** a needed page is not in RAM, so it is loaded from disk and the instruction repeats. [More](content.md#page-faults)
- **Thrashing:** the system spends more time moving pages than doing useful work. Adding RAM is the main fix. [More](content.md#thrashing)
- **Address translation:** the page number becomes a frame number, and the offset stays the same. [More](content.md#address-translation)
- **TLB:** a cache of recent page table entries that avoids a second memory read. [More](content.md#translation-lookaside-buffer-tlb)
- **Swapping vs paging:** swapping moves a whole process, while paging moves small blocks. [More](content.md#swapping-and-partitioning)
- **Fragmentation:** fixed partitions waste space inside, and variable partitions leave gaps between. Paging avoids most of both. [More](content.md#partitioning)
- **Pipe vs queue vs shared memory:** simple stream, many processes, or fast access to large data. [More](content.md#choosing-an-ipc-method)
- **Calculations:** address translation, page table size and access time. [More](equations.md)

## Lesson 2: File Systems

### Module takeaways

- **File systems:** they organise data into files and record which sectors each file uses. [More](content.md#file-systems)
- **Boot sector:** holds the first code needed to load the operating system. If it is damaged, the computer may not start. [More](content.md#boot-sector)
- **Volumes and partitions:** a partition is part of one drive. A volume is formatted storage that can also span several drives. [More](content.md#volumes-and-partitions)
- **Directory structure:** files are arranged in a hierarchy that starts at the root directory. [More](content.md#directory-structure)
- **Symbolic links and virtual roots:** a symbolic link makes a file appear in another place. A virtual root hides everything above a user's own directory. [More](content.md#symbolic-links-virtual-roots-and-virtual-files)
- **File attributes:** control whether a file is hidden, read-only, executable or part of the system. Permissions can be set for groups. [More](content.md#file-attributes-and-permissions)

### Also know

- **File allocation table:** a look-up table of every sector on the disk. Damage to it can make files impossible to find. [More](content.md#file-allocation-table-fat)
- **Sector size:** small sectors waste less space but are harder to track. Files waste half a sector on average. [More](content.md#choosing-a-sector-size)
- **Hidden is not secure:** hiding prevents mistakes, while permissions control access. [More](content.md#ways-to-control-access-to-a-file)
- **Not a backup:** partitions and spanned volumes do not protect against disk failure. [More](content.md#volumes-and-partitions)
- **Calculations:** sectors, wasted space and maximum capacity. [More](equations.md#sectors-needed-by-a-file)

## Lesson 3: File Formats and Storage Options

### Module takeaways

- **Types of file system:** FAT32 works almost everywhere but limits files to 4 GB. NTFS, APFS and ext4 offer more features on their own systems. [More](content.md#types-of-file-system)
- **File compression:** removes repeated or predictable data to save space, but uses CPU time. [More](content.md#file-compression)
- **Automatic compression:** happens without user action. It can speed up slow disks but may slow down fast ones. [More](content.md#automatically-compressed-file-systems)
- **Encryption:** data can be read only with the key, even if the drive is stolen. [More](content.md#file-encryption)
- **File formats:** binary is small and fast. XML is larger but easier to read and change. [More](content.md#file-format-trade-offs)
- **Run-length encoding:** stores a count and a value for each run. It works well only when values repeat in a row. [More](content.md#run-length-encoding-rle)

### Also know

- **Compression ratio:** original size divided by compressed size. Above 1 means smaller. [More](equations.md#compression-ratio-and-space-saved)
- **Huffman:** short codes for common values and long codes for rare ones. [More](content.md#huffman-compression)
- **Lossless vs lossy:** lossless restores the exact file. Lossy is smaller but loses detail. [More](content.md#lossless-and-lossy-compression)
- **Compress before encrypting:** encrypted data does not compress well. [More](content.md#file-encryption)
- **Resilience:** write and check a new copy before deleting the old one. [More](content.md#file-system-resilience)
- **Header:** stores details such as the version, which helps new software open old files. [More](content.md#file-formats)
