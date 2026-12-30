# Week 5 - Example Answers

Practice questions based on the module's topics unless marked otherwise. For how to pick up marks, see [Practice exam](../practice_exam.md#how-to-pick-up-marks).

## Contents

- [Paging and page faults (exam style)](#paging-and-page-faults-exam-style)
- [Virtual memory and its trade-offs](#virtual-memory-and-its-trade-offs)
- [From partitioning and swapping to paging](#from-partitioning-and-swapping-to-paging)
- [Inter-process communication and access control](#inter-process-communication-and-access-control)
- [Memory protection and privilege levels](#memory-protection-and-privilege-levels)
- [Static vs dynamic linking](#static-vs-dynamic-linking)
- [Designing storage for a company server (exam style)](#designing-storage-for-a-company-server-exam-style)
- [How file system structure supports storage and access](#how-file-system-structure-supports-storage-and-access)
- [Why hidden and system files are treated differently](#why-hidden-and-system-files-are-treated-differently)
- [Partitions vs spanned volumes](#partitions-vs-spanned-volumes)
- [Automatic file compression (exam style)](#automatic-file-compression-exam-style)
- [How compression and encryption affect storage and security](#how-compression-and-encryption-affect-storage-and-security)
- [Choosing a file format](#choosing-a-file-format)
- [Run-length encoding vs Huffman compression](#run-length-encoding-vs-huffman-compression)
- [How a file system protects against data loss](#how-a-file-system-protects-against-data-loss)

## Paging and page faults (exam style)

A computer uses 4 KB pages. A memory access takes 100 ns and a page fault takes 8 ms. Page 2 of a process is in frame 14.

**(a) Convert logical address 8300 to a physical address.**

- Page size = 4 × 1024 = 4096 bytes
- Page number = 8300 / 4096 = 2.03, so page **2**
- Offset = 8300 - (2 × 4096) = **108**
- Page 2 is in frame 14
- Physical address = (14 × 4096) + 108 = 57,344 + 108 = **57,452**

**(b) Calculate the average access time if 1 access in 1000 causes a page fault.**

- Page fault time = 8 ms = 8,000,000 ns
- Average = (0.999 × 100) + (0.001 × 8,000,000)
- Average = 99.9 + 8000 = 8099.9 ns, or about **8.1 µs**

This is about 81 times slower than a normal memory access.

**(c) Critically analyse what this result suggests about the system.**

Only 0.1% of accesses cause a page fault, but they account for almost all of the average time. This is because the disk is about 80,000 times slower than memory. A fault rate that seems small can therefore ruin performance.

The likely cause is that the active programs need more pages than physical memory can hold. Each new page replaces one that is soon needed again. If this continues, the system is thrashing: it spends more time moving pages than running programs. The effect is worst when a user moves quickly between several large applications. A program that keeps using a few pages would have far fewer faults, because of locality.

**(d) Critically evaluate two ways to improve performance.**

The first option is to add RAM. More active pages can then stay in memory, so fewer faults occur. If the rate fell to 1 in 100,000, the average would drop to about 180 ns. This deals with the cause, but costs money and brings little benefit once the active pages already fit.

The second is to replace the hard disk with an SSD. If a fault took 0.1 ms, the average would be about 200 ns at the original fault rate. This helps every fault and also speeds up other file access. However, the faults still happen, and demand could grow until they become a problem again.

I would add RAM first, because it reduces the number of faults. An SSD is a good second step, or a better first one if memory cannot be expanded. These are changes to average memory access time, so whole programs may not improve by the same amount.

**Key points:** page and offset, unit conversion, small fault rate with a large effect, thrashing and locality, cause vs symptom, figures for each improvement, judgement.

## Virtual memory and its trade-offs

Virtual memory lets programs use more memory than is physically installed. The operating system keeps most pages on disk and loads them into RAM when needed. This changes RAM from a fixed limit into a store for the most useful parts of each program.

It has several benefits. More programs can stay open, and one program can be larger than physical memory. Programmers do not need to design around a certain amount of RAM. Keeping more processes ready also means that the CPU is less likely to be idle while some wait for I/O.

The main cost is speed. When a needed page is missing, a page fault occurs and the program waits for the disk. This works well if programs keep using the same few pages, but badly if they need more than RAM can hold. Repeated page faults lead to thrashing.

There is also extra complexity. Page tables use memory, and every address must be translated. A TLB hides most of this cost by storing recent translations. The operating system must also choose which pages to remove, and a poor choice causes more faults.

Virtual memory is worthwhile for general-purpose computers, because flexibility matters and most programs show good locality. It should support enough physical memory, not replace it. In real-time systems, critical code should stay in RAM because the delay from a page fault is hard to predict.

**Key points:** definition, benefits to users and programmers, page faults, thrashing, translation and TLB, locality, judgement by type of system.

## From partitioning and swapping to paging

An operating system must fit many processes into limited memory. If too few are loaded, they may all be waiting for I/O while the CPU sits idle.

Fixed partitions are the simplest method, but a process rarely fills its partition. A 3 MB process in a 4 MB partition wastes 1 MB. Variable partitions match each process, but gaps appear as processes leave. There may be enough free memory in total, yet no single gap large enough. Compaction joins the gaps, but takes CPU time.

Swapping helps by moving a waiting process to disk, so that a ready one can use its memory. However, it moves the whole process, even if only a small part is needed.

Paging solves the main problem with partitions. It divides programs into small pages that can go in any free frame, so no continuous space is needed. Only part of the last page is wasted. Demand paging goes further by loading only the pages in use, which leaves room for more processes.

These benefits are not free. Each process needs a page table, and addresses must be translated. If memory is too small for all the active pages, frequent page faults can cause thrashing.

Paging is the best choice for general-purpose systems, because it uses memory efficiently and adapts to changing demand. Fixed partitions may still suit a small embedded system with a few known tasks, where simplicity and predictable timing matter more.

**Key points:** need for several processes, waste in each method, swapping a process vs a page, page tables, thrashing, judgement by system.

## Inter-process communication and access control

Processes have private memory, so they cannot read each other's data directly. Inter-process communication provides controlled ways to exchange it.

A pipe sends data in order from one process to another. It suits a simple stream, such as passing one program's output to the next. It becomes awkward with many processes, because each pair needs its own connection. A named pipe also allows unrelated programs to connect.

A message queue is more flexible. Several processes can add messages and several can read them. For example, a web server could place orders in a queue, and any free worker could take the next. Each message carries some overhead, so this is less suitable for large data.

Shared memory is usually fastest, because processes access the same block directly. It suits a large table that several processes update. The risk is that one may read data while another is changing it. A semaphore prevents this by allowing one process in at a time, but makes others wait.

The operating system must control access to all three. Otherwise, a harmful program could read private messages or change shared data. It should grant only the permissions that each process needs.

No single method is best. Pipes suit simple streams, queues suit many separate tasks, and shared memory suits large data if the added risk can be managed.

**Key points:** private memory as the reason, how each method works, example and limit for each, semaphore, permissions, judgement by use.

## Memory protection and privilege levels

Memory protection makes sure that a process can use only its own memory. Privilege levels limit the instructions and hardware that it can use. Together, they stop one program from damaging the rest of the system.

Consider an airline booking server used by many travel agents. Without protection, a programming error could overwrite the scheduler and stop every booking. A dishonest user could also read another company's data. With protection, an invalid access causes a fault. The operating system can end that program while the others continue.

Ordinary programs run in user mode. If one needs a file or device, it must ask the kernel, which checks the request before acting. Only the kernel can access all memory and run every instruction.

There are costs. Entering the kernel takes time, and isolated processes need inter-process communication to share data. Protection is not complete either. A fault in the kernel can still affect everything, and a user with administrator rights may allow harmful software to run.

These costs are clearly justified on servers and personal computers, which run software from many sources. A small device with one trusted program may leave protection out to save cost and time. However, this becomes risky if the device is connected to a network.

**Key points:** memory protection vs privilege, reliability and security, server example, kernel checks, overhead, remaining risks, judgement by system.

## Static vs dynamic linking

Linking joins a program with the library code that it uses. The two methods differ in when that code is loaded.

Static linking puts everything into one program, which is loaded at the start. All features are ready, so performance is consistent. The weakness is memory use. If a user needs only 5% of the features, the other 95% of the code still takes up space.

Dynamic linking loads the core first and adds modules when needed. This reduces memory use at the start and lets several programs share one library. It also makes very large applications practical. However, the first use of a feature may cause a delay while its code is read from disk.

The choice depends on the system. A desktop image editor has many features that are rarely used, so dynamic linking is suitable. A short delay is acceptable. In a braking system, a delay at the wrong moment could be dangerous. Static linking is safer there, because all the code is loaded before it is needed.

Virtual memory reduces the difference, since unused pages of a statically linked program can stay on disk. This may bring back the same loading delay, so critical code should also be kept in RAM.

**Key points:** when code is loaded, memory use, consistent speed, shared libraries, example of each, judgement by workload.

## Designing storage for a company server (exam style)

A company server stores 10,000 small customer files and a few large training videos. Twenty staff in several departments share it.

**(a) A customer file is 10,000 bytes. Calculate the space it uses and wastes with 4096-byte sectors.**

- Sectors = 10,000 / 4096 = 2.44, rounded up to **3**
- Space used = 3 × 4096 = **12,288 bytes**
- Waste = 12,288 - 10,000 = **2288 bytes**

**(b) Estimate the total waste for 10,000 files with 4096-byte and 512-byte sectors.**

On average, a file wastes half a sector.

- 4096-byte sectors: 10,000 × 2048 = 20,480,000 bytes = **20.48 MB**
- 512-byte sectors: 10,000 × 256 = 2,560,000 bytes = **2.56 MB**

**(c) Critically analyse which sector size suits this server.**

Smaller sectors waste 8 times less space, because the unused part of each file's last sector is smaller. This seems to suit thousands of small files. However, the file system must record every sector. A 1 MiB section of video needs 2048 sectors of 512 bytes, but only 256 sectors of 4096 bytes. The extra entries make the table larger and slower to manage. On a hard disk, a file split into more pieces may also need more head movement.

The saving is only about 18 MB, which is tiny on a modern disk. I would therefore choose 4096-byte sectors, because simpler management matters more than the lost space. Smaller sectors would make sense only on a very small device, or with millions of tiny files.

**(d) Critically evaluate how the directory structure and permissions should protect the data.**

Each department should have its own directory below the root. This keeps related files together and allows one set of rules for the whole group. Group permissions can then let sales staff change customer files, while others cannot open them. The videos can be read-only for everyone. The limitation is management: permissions must be updated when staff change jobs, or old rights will remain.

A virtual root directory suits temporary staff. They see only their own area, so they cannot browse or delete other files. However, it is less convenient if they later need shared documents. A symbolic link could provide a route to these files, but only where permissions also allow it.

Hiding folders is useful for reducing mistakes, but should not be the main protection, because some users can display hidden files. Group permissions should therefore come first, with virtual roots for users who need stricter limits. Backups are still needed, since permissions do not protect against disk failure.

**Key points:** rounding up, average waste, space vs number of sectors, size of the saving in context, group permissions, virtual root vs symbolic link, hidden is not secure, judgement.

## How file system structure supports storage and access

A disk stores only numbered sectors of bytes. A file system turns these into named files and directories. Without it, users would need to remember which sectors held each document.

It does this by recording which sectors belong to each file. In the FAT file system, a table holds this information for the whole disk. The table also shows which sectors are free, so the space from deleted files can be reused. Faulty sectors can be marked so that they are avoided.

The directory hierarchy adds organisation. It starts at the root and divides into sub-directories. A company can keep accounts, stock and customer records apart, which makes files easier to find and allows different access rules.

This structure explains several everyday effects. A tiny file uses more disk space than its size suggests, because it fills a whole sector. A file may load slowly from a hard disk if its sectors are scattered. A disk may also be unreadable on another computer that does not support its file system.

There are trade-offs. Smaller sectors waste less space but need a larger table. The table itself is a weak point, because damage to it can make undamaged files impossible to find. A good file system therefore balances speed, space, compatibility and fault tolerance rather than aiming for one alone.

**Key points:** sectors vs files, allocation table, free and bad sectors, hierarchy, visible effects, sector size, table as a weak point, judgement.

## Why hidden and system files are treated differently

Some files are needed by the operating system but are rarely useful to ordinary users. Changing or deleting one could stop programs from working, or prevent the computer from starting. File attributes tell the operating system how to treat them.

The hidden attribute keeps a file out of normal view. This reduces clutter and accidental changes. The system attribute marks a file as part of the operating system, so usually only a superuser can change it. Read-only files can be opened but not altered. The executable attribute controls whether a file can be run as a program.

These attributes offer different levels of protection. Hiding is weak, because a user may be able to display hidden files. Read-only prevents mistakes, but a user with enough rights can remove it. Permissions are stronger, because the operating system checks them each time. Linux, for example, can give a group read access while blocking everyone else.

There is a cost in convenience. A user may be unable to fix a problem or install software without an administrator. Administrator accounts also remain a risk, since harmful software running with those rights can change protected files.

Attributes work best in layers. Hiding should prevent mistakes, while permissions provide the real security. Users should have only the rights that they need.

**Key points:** reason for protection, purpose of each attribute, hidden vs protected, group permissions, convenience, administrator risk, judgement.

## Partitions vs spanned volumes

A partition divides one physical drive into separate sections. A spanned volume does the opposite: it joins space from several drives into one. In both cases, the operating system hides the physical layout, so the user simply sees drives.

Partitions suit a computer that needs separate areas. For example, one disk can hold both Windows and Linux, each with its own file system. Keeping user data apart from the operating system also makes it easier to reinstall the system. The drawback is that space cannot be shared freely. One partition may be full while another is almost empty.

A spanned volume suits data that needs more room than one drive provides. Two 4 TB drives can appear as a single 8 TB volume, which is easier than deciding which drive should hold each file. The weakness is reliability. If either drive fails, the whole volume may be lost, so using more drives increases the risk.

Partitions do not solve this problem either, because every partition on a failed disk is affected. Neither method replaces a backup.

I would use partitions to separate systems or types of data on one drive. I would use a spanned volume only where capacity matters most and the data is backed up.

**Key points:** both defined, abstraction, dual boot, wasted free space, larger capacity, failure risk, backup, judgement.

## Automatic file compression (exam style)

A server stores documents on a hard disk. An average file has 200 sectors. Seek time is 8 ms, and each sector takes 0.1 ms to read. Automatic compression halves the file size, and decompression takes 4 ms.

**(a) Calculate the time to read a file with and without compression.**

- Uncompressed = 8 + (200 × 0.1) = 8 + 20 = **28 ms**
- Compressed = 8 + (100 × 0.1) + 4 = 8 + 10 + 4 = **22 ms**
- Time saved = (28 - 22) / 28 = **21.4%**

**(b) Calculate the break-even decompression time.**

- Compressed time before decompression = 8 + 10 = 18 ms
- Break-even = 28 - 18 = **10 ms**

Compression makes reading faster as long as decompression takes less than 10 ms.

**(c) Critically analyse how the result would change on an SSD with a 0.1 ms access time and 0.001 ms per sector.**

- Uncompressed = 0.1 + (200 × 0.001) = **0.3 ms**
- Compressed = 0.1 + (100 × 0.001) + 4 = **4.2 ms**

Compression now makes reading 14 times slower. The hard disk took so long to read each sector that halving the number saved more time than decompression used. The SSD reads the whole file in 0.3 ms, so there is almost no time to save and the CPU becomes the bottleneck. The space saving is the same in both cases. Compression therefore improves speed only when storage is slow compared with the CPU.

**(d) Critically evaluate whether the company should use automatic compression.**

On the hard disk, compression halves the space used and also makes reading faster. Users do not need to do anything. Documents suit it well, because text contains many repeated patterns.

There are limits. Writing also needs CPU time, which could slow the server when many people save files. Photos and videos are usually compressed already, so they would cost CPU time for little gain. A small amount of damage could also make a whole file unreadable, so backups matter more.

On an SSD, a lightweight method would be needed. It gives a slightly lower ratio, but decompresses much faster. SSD space costs more, so saving it may still be worthwhile.

I would enable automatic compression for documents on the hard disk, and exclude files that are already compressed. If the company moves to SSDs, it should test a lightweight method first.

**Key points:** both times and break-even with units, bottleneck moves from disk to CPU, type of data, writing as well as reading, fault tolerance, judgement for each storage type.

## How compression and encryption affect storage and security

Compression and encryption both change how a file is stored, but for different reasons. Compression reduces its size. Encryption prevents others from reading it.

Compression removes repeated patterns. Huffman coding, for example, gives short codes to common values. This saves disk space and can make a file faster to read from a slow disk. The cost is CPU time, and a small error may make the whole file unreadable. It gives no real security, because anyone with the right program can decompress the file.

Encryption protects data even if a drive is stolen. File permissions cannot do this, because a thief can connect the drive to another computer that ignores them. The costs are CPU time and the need to manage keys. A lost key usually means lost data. Encryption also does not help if a user is tricked into opening a file for an attacker.

The two can be combined, but the order matters. Compression should come first. Encrypted data looks random, so there are few patterns left to compress.

The choice depends on the data. A public archive needs compression but not encryption. A laptop with medical records needs encryption, even if it saves no space. Backups of private data benefit from both, with a copy of the key kept somewhere safe.

**Key points:** different purposes, CPU cost of each, error risk, encryption vs permissions, key management, compress first, judgement by data.

## Choosing a file format

A file format decides how data is arranged in a file. The main choice is between compact binary formats and more flexible text formats, such as XML.

Consider a dealer who stores details of cars. With fixed-length records, each car takes 23 characters, so three cars need 69. A program can jump directly to any car by multiplying its position by 23. This is small and fast. However, adding a field for colour means rewriting the whole file, and every program that reads it must change too.

In an XML style, the same data needs 301 characters, over four times as much. The program must also read each record in turn, because their lengths vary. In return, tags show what each value means, new fields can be added easily, and people can read and repair the file.

Compatibility matters as well. A well-known standard can be opened by many programs, while a private format may become unreadable if its software disappears. A version number in the header helps newer software to support older files.

I would use XML for sharing small amounts of data between companies, because clarity matters more than size. For millions of sensor readings in a fixed form, I would use binary. For a very large set of car records, a database would be better than either.

**Key points:** size and speed with figures, direct access vs reading in turn, ability to change, readability, standards and versions, judgement by use.

## Run-length encoding vs Huffman compression

Both methods are lossless, but they look for different kinds of redundancy. Run-length encoding (RLE) looks for the same value repeated in a row. Huffman compression looks for values that are common across the whole file.

RLE stores each run as a count and a value. A row of 100 white pixels becomes just two numbers. It is very simple and fast, so it suits line drawings and images with few colours. Its weakness is data without runs. If every pixel is different, simple RLE needs two bytes for each one and doubles the file size.

Huffman gives common values short codes and rare values long ones. It suits text, because some letters appear much more often than others, even though they are rarely repeated side by side. It is more complex, since it must count the values first and store the table of codes. If all values are equally common, it saves very little.

Neither suits a detailed photo. A lossy method such as JPEG makes the file much smaller by removing detail that people are unlikely to notice. This would not be acceptable for a program or a bank record, where every bit matters.

The best method therefore depends on the pattern in the data. RLE suits long runs, Huffman suits uneven frequencies, and lossy methods suit photos and video.

**Key points:** kind of redundancy, example of each, worst cases, cost of the code table, lossless vs lossy, judgement by data.

## How a file system protects against data loss

A file system can fail while it is changing data. If power is lost while an existing file is being overwritten, part of the old version is gone and the new one is incomplete. Both may be lost.

One solution is to write a new copy first, check it, and only then delete the old one. The worst result is losing the latest changes. Journaling is another approach. The system records what it is about to do, so after a failure it can finish or undo the change. Both methods need extra writing, which reduces performance.

Data held in memory is also at risk. Caching makes writing faster, but anything not yet on disk disappears in a power cut. Writing it to disk sooner is safer but slower. Autosave uses a middle approach, limiting the loss to a few minutes of work.

These methods do not protect against every problem. RAID can keep a system running after a disk fails, but it also copies mistakes, such as deleting the wrong file. Backups kept elsewhere are still needed.

The right level depends on the cost of losing data. A bank should confirm that each payment is safely stored, even if this is slower. For a home computer, journaling, autosave and regular backups give a sensible balance.

**Key points:** risk of overwriting, copy first, journaling, cached data, RAID vs backup, performance cost, judgement by consequence.
