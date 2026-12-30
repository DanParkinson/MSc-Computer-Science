# Week 5 - Memory Management and File Systems

**Other files:** [Key takeaways](key_takeaways.md) · [Equations](equations.md) · [Example answers](example_answers.md) · [Quiz](quiz.md) · [Practice exam](../practice_exam.md)

## Contents

- **[Virtual memory](#virtual-memory)**: [Page faults](#page-faults) · [Page replacement](#page-replacement) · [Thrashing](#thrashing) · [Improving performance](#improving-virtual-memory-performance)
- **[Paging](#paging)**: [Page tables](#page-tables) · [Address translation](#address-translation) · [Translation lookaside buffer (TLB)](#translation-lookaside-buffer-tlb) · [Large page tables](#large-page-tables)
- **[Swapping and partitioning](#swapping-and-partitioning)**: [Swapping](#swapping) · [Partitioning](#partitioning) · [Comparison](#comparison-of-memory-management-methods)
- **[Memory allocation](#memory-allocation)**: [Static and dynamic](#static-and-dynamic-allocation) · [Fragmentation and leaks](#memory-fragmentation-and-leaks) · [Linking](#static-and-dynamic-linking)
- **[Memory protection](#memory-protection)**: [Privilege levels](#privilege-levels)
- **[Inter-process communication (IPC)](#inter-process-communication-ipc)**: [Pipes](#pipes) · [Message queues](#message-queues) · [Shared memory](#shared-memory) · [Choosing a method](#choosing-an-ipc-method)
- **[File systems](#file-systems)**: [File allocation table (FAT)](#file-allocation-table-fat) · [Choosing a sector size](#choosing-a-sector-size) · [Boot sector](#boot-sector) · [Types of file system](#types-of-file-system)
- **[Volumes and partitions](#volumes-and-partitions)**
- **[Directory structure](#directory-structure)**: [Symbolic links, virtual roots and virtual files](#symbolic-links-virtual-roots-and-virtual-files)
- **[File attributes and permissions](#file-attributes-and-permissions)**: [Group permissions](#group-permissions) · [Ways to control access to a file](#ways-to-control-access-to-a-file)
- **[File compression](#file-compression)**: [Lossless and lossy compression](#lossless-and-lossy-compression) · [Run-length encoding (RLE)](#run-length-encoding-rle) · [Huffman compression](#huffman-compression) · [Automatically compressed file systems](#automatically-compressed-file-systems)
- **[File encryption](#file-encryption)**
- **[File-system resilience](#file-system-resilience)**
- **[File formats](#file-formats)**: [Text, XML and binary formats](#text-xml-and-binary-formats) · [File format trade-offs](#file-format-trade-offs)
- **[Managing files](#managing-files)**

## Virtual memory

**Virtual memory** makes memory appear larger than it really is. It keeps most data on disk and loads only the parts in use into physical memory.

| | Physical memory | Virtual memory |
| --- | --- | --- |
| What it is | The actual memory chips (RAM) | The larger memory that programs see |
| Also called | Real or main memory | Logical memory |
| Size limit | Chips installed | Mainly disk capacity |
| Speed | Fast | Slow when data must come from disk |

```text
   Virtual memory (mostly on disk)          Physical memory
   +--------------------------+            +----------------+
   | Process A: pages 0 1 2 3 |  page in   |  A1  A2        |
   | Process B: pages 0 1 2   | ---------> |  B0            |
   | Process C: pages 0 1 2 3 | <--------- |  C3            |
   +--------------------------+  page out  +----------------+
```

**Why it is needed:** RAM is limited and costs more than disk space, but users want many programs open at once.

| Benefit | Cost |
| --- | --- |
| More programs can stay open | Disk access is far slower than RAM |
| A program can be larger than RAM | Every address must be translated |
| Programmers need not know how much RAM there is | Page tables use memory |
| Each process has its own protected space | The operating system and hardware are more complex |

**Why it works: locality.** A program uses only a small part of its code and data at any moment. RAM acts like a cache for the disk. See [Week 2](../week_2_making_memories/content.md#locality).

**It does not make memory faster.** It improves overall output by letting more programs run, but each page brought from disk causes a long delay.

### Page faults

A **page** is a small, fixed-size block of virtual memory, often 4 KB. A **page fault** happens when a program needs a page that is not in physical memory.

1. The hardware detects that the page is missing and interrupts the program.
2. The operating system finds the page on disk.
3. If memory is full, it chooses a page to remove, and saves that page if needed.
4. It loads the required page and updates the page table.
5. The program repeats the same instruction.

**Demand paging** means loading each page only when it is needed. This saves memory and avoids loading pages that are never used.

A page fault is normal, not a program error. See [exceptions](../week_4_operating_system_concepts/content.md#four-classes-of-exception).

**Useful terms:**

- **Paging supervisor:** the part of the OS that manages pages.
- **Swap file** or **page file:** the disk space used for virtual memory.
- **Swap disk:** the disk that holds it. A separate fast disk avoids competing with other file access.

### Page replacement

**Page replacement** chooses which page leaves when memory is full. The aim is to remove the page least likely to be needed soon.

- **Least recently used (LRU)** removes the page unused for the longest time.
- **Limitation:** exact LRU is hard to implement for paging, so systems use approximations.
- **Bad choice:** removing a page just before it is needed causes another page fault.

### Thrashing

**Thrashing** is when the system spends more time moving pages to and from disk than doing useful work.

**Cause:** the active programs together need more pages than physical memory can hold. Each page brought in pushes out another that will soon be needed.

**Signs:** heavy disk activity, slow response and little useful CPU work.

| Solution | How it helps | Trade-off |
| --- | --- | --- |
| **Add RAM** | More active pages fit | Cost |
| **Close or limit programs** | Lowers demand | Fewer programs available |
| **Better page replacement** | Keeps useful pages | Cannot fix a severe shortage |
| **Faster disk or SSD** | Each page fault takes less time | Hides the problem rather than fixing it |
| **Spread work over several computers** | Each has less demand | Cost and complexity |

Cache can also thrash, when blocks [compete for the same set](../week_2_making_memories/content.md#cache-mapping). The idea is the same, but this kind involves the disk.

### Improving virtual memory performance

- **Enough RAM** for the main programs. Virtual memory should be a backup, not a replacement.
- **Pinned pages** always stay in physical memory. This gives important OS code steady performance, but leaves less room for other programs.
- **A TLB** makes [address translation](#translation-lookaside-buffer-tlb) faster.

**Real-time systems:** page faults make timing hard to predict, so critical code should stay in RAM.

For the effect on access time, see [Equations](equations.md#average-access-time-with-page-faults).

## Paging

**Paging** divides each program into fixed-size **pages**, and physical memory into **frames** of the same size. Any page can go in any free frame.

**Why it helps:** a program does not need one continuous block of memory. Only part of its last page is wasted.

### Page tables

A **page table** records which frame holds each page. There is normally one for each process.

```text
Process A page table                Physical memory
Page 0 --> frame 18                 Frame 13: page 1 of A
Page 1 --> frame 13                 Frame 14: page 2 of A
Page 2 --> frame 14                 Frame 15: page 3 of A
Page 3 --> frame 15                 Frame 18: page 0 of A
```

A page may return to a **different frame** each time it is loaded, so the table must be updated.

### Address translation

- **Logical address** (virtual): used by the program.
- **Physical address** (real): the actual place in memory.

```text
Logical address:    [ page number  |  offset ]
                          |             |
                     page table         | (unchanged)
                          v             v
Physical address:   [ frame number |  offset ]
```

The page number changes into a frame number. The **offset**, which is the position inside the page, stays the same.

The **memory management unit (MMU)** does this in hardware, as it is needed for every memory access. See the [worked example](equations.md#translating-a-paged-address).

### Translation lookaside buffer (TLB)

**Problem:** the page table is in memory. Each access could need two memory reads: one for the table and one for the data. This would double the access time.

**Solution:** a **TLB** is a small, fast cache of recently used page table entries.

| | TLB hit | TLB miss |
| --- | --- | --- |
| Meaning | The page's entry is in the TLB | The page table must be read |
| Memory reads | One | Two |

Most accesses hit, because programs keep using the same few pages.

**A TLB miss is not a page fault.** After a TLB miss, the page may still be in RAM.

### Large page tables

A big virtual address space needs a very large page table.

| Solution | How it works | Trade-off |
| --- | --- | --- |
| **Page the page table** | Keeps only part of the table in RAM | Finding an entry may cause a page fault |
| **Two-level table** | A **page directory** points to smaller page tables | Extra memory read on a TLB miss |
| **Inverted page table** | One entry per physical **frame**, found using a hash | Several pages may share a hash, so a search may be needed |

**Choosing a page size:**

| | Small pages | Large pages |
| --- | --- | --- |
| Wasted space in the last page | Less | More |
| Page table size | Larger | Smaller |
| Unneeded data loaded | Less | More |

## Swapping and partitioning

These are simpler ways to share memory between processes. Their limits explain why paging is used.

### Swapping

**Swapping** moves a **whole process** between memory and disk.

- **Why:** if every process in memory is waiting for I/O, the CPU is idle. Swapping one out makes room for a process that is ready.
- **Limitation:** moving a whole process is slow, and swapping is itself I/O.
- **Improvement:** paging moves only the parts needed.

Some texts use "swapping" for moving pages too, so check how a question uses the word.

### Partitioning

**Partitioning** divides memory into sections and puts one process in each.

| | Fixed partitions | Variable partitions |
| --- | --- | --- |
| Size | Set in advance, and may be unequal | Matches each process |
| Strength | Simple | Little waste at first |
| Weakness | Unused space **inside** a partition | Small gaps form **between** processes |
| Name for the waste | Internal fragmentation | External fragmentation |

**Fixed example:** a 3 MB process in a 4 MB partition wastes 1 MB.

**Variable example:** memory has free gaps of 6, 6 and 4 MB. A 10 MB process cannot fit, even though 16 MB is free.

**Compaction** moves processes together to join the gaps. It uses a lot of CPU time.

**Base address:** a process may be loaded somewhere different each time. The hardware adds the process's starting address to each logical address.

### Comparison of memory management methods

| Method | Main strength | Main weakness |
| --- | --- | --- |
| **Fixed partitions** | Simple | Wasted space inside partitions |
| **Variable partitions** | Fits each process | Gaps, and slow compaction |
| **Swapping** | Frees memory for ready processes | Moves whole processes |
| **Paging** | No need for continuous memory | Page tables and translation |
| **Virtual memory with demand paging** | Loads only what is needed | Page faults and possible thrashing |

## Memory allocation

**Memory allocation** gives a task temporary ownership of some memory. The task must release it when finished.

### Static and dynamic allocation

| | Static | Dynamic |
| --- | --- | --- |
| When | Program starts | While the program runs |
| Size | Fixed | Changes as needed |
| Strength | Simple and predictable | Uses only what is needed |
| Weakness | May reserve too much or too little | Slower, with a risk of leaks and fragmentation |
| Example | A fixed-size table | Opening a large image |

Each task also gets a **stack**, a region for small amounts of data used as the code runs.

### Memory fragmentation and leaks

| Problem | Cause | Effect |
| --- | --- | --- |
| **Fragmentation** | Blocks are allocated and freed in different orders | Free memory is scattered, so allocation gets slower |
| **Memory leak** | A program does not release memory it has finished with | Available memory slowly runs out |

### Static and dynamic linking

**Linking** joins a program with the library code it uses.

| | Static linking | Dynamic linking |
| --- | --- | --- |
| Loaded | All code at the start | Extra modules when needed |
| Memory use | Larger | Smaller at first |
| Speed | Consistent | A delay when a feature is first used |
| Sharing | Each program has its own copy | Several programs can share one library |
| Best for | Real-time systems | Large desktop applications |

**Example:** if a user needs only 5% of a program's features, static linking wastes 95% of its code space.

On Windows, shared libraries are called **dynamic link libraries (DLLs)**.

## Memory protection

**Memory protection** stops a process from using memory that belongs to another process or to the operating system.

| Reason | Without protection |
| --- | --- |
| **Reliability** | One faulty program could crash others, or the whole system |
| **Privacy** | An email program with a virus could read an open document |
| **Security** | One customer on a shared server could steal another's data |

**How it works:** each process has its own page table, so it can reach only its own pages. An invalid access causes a fault, and the operating system may end the program.

**Trade-off:** isolation makes it harder for programs to share data. They must use [inter-process communication](#inter-process-communication-ipc).

Threads in the **same process** do share memory. See [process vs thread](../week_4_operating_system_concepts/content.md#process-vs-thread).

### Privilege levels

**Privileges** control what a user or program is allowed to do.

| | User mode | Kernel mode |
| --- | --- | --- |
| Memory | Its own only | Any |
| CPU instructions | Limited | All |
| Hardware | Only by asking the kernel | Direct |
| If a rule is broken | The request is blocked, and the process may be ended | A fault may crash the system |

- The kernel checks each request before acting on it.
- Limits on a process also apply to its threads and to programs it starts.
- **Administrator, supervisor** and **superuser** mean much the same: a user with extra rights. This is not the same as kernel mode.

**Trade-off:** strict limits improve safety, but add checks and can inconvenience users. Systems without privilege levels are simpler, but suitable only where all software is trusted.

See [user mode and kernel mode](../week_4_operating_system_concepts/content.md#user-mode-and-kernel-mode).

## Inter-process communication (IPC)

**Inter-process communication** lets separate processes exchange data under the operating system's control.

**Why it is needed:** processes have private memory, so they cannot simply read each other's data.

### Pipes

A **pipe** sends data from one process to another in order, **first in, first out (FIFO)**.

```text
Process A --> [ buffer in memory ] --> Process B
```

- Usually one-way. Two pipes allow communication in both directions.
- The buffer lets the sender and receiver run at different times.

| | Ordinary pipe | Named pipe |
| --- | --- | --- |
| Who can use it | Related processes, started from the same parent | Unrelated processes that know the name |
| Why | Others have no way to find it | Its name is agreed in advance |

**Limitation:** a pipe connects two points. Linking many processes needs many pipes.

### Message queues

A **message queue** holds messages that permitted processes can add or remove.

A **message** normally has a header, which says what type it is, and a block of data. Both sides must agree on the format.

| Pattern | Producers | Consumers |
| --- | --- | --- |
| **Point-to-point** | One | One |
| **Fan-out** | One | Many |
| **Fan-in** | Many | One |
| **Collective** | Many | Many |

- **Remove a message:** only one process handles it.
- **Leave it in the queue:** others can read it too, like a broadcast.

**Example:** Windows uses messages to report mouse clicks and button presses to programs.

**Limitation:** messages have overhead, which makes them slow for large amounts of changing data.

### Shared memory

**Shared memory** is a block that several processes can access directly.

- **Strength:** fast, because data does not have to be sent in messages.
- **Weakness:** two processes may change the same data at once, or one may read a half-finished update.
- **Solution:** a **semaphore** signals whether the memory is in use. This gives **mutual exclusion**: only one process uses the data at a time.
- **Trade-off:** processes may have to wait.

### Choosing an IPC method

| | Pipe | Message queue | Shared memory |
| --- | --- | --- | --- |
| Best for | A stream between two processes | Many processes, separate tasks | Large data used by several processes |
| Data sent as | A stream of bytes | Structured messages | Direct access, nothing is sent |
| Speed | Good | Lower for large data | Fastest |
| Flexibility | Low | High | High |
| Who coordinates access | Mostly the OS | Mostly the OS | The programmer |
| Main risk | Too many pipes | Message overhead | Race conditions |

**Why access control matters:** IPC opens a controlled gap in memory protection. Without permission checks, a harmful program could read or change another's data.

## File systems

A **file system** organises data on a storage device into files, and keeps track of where each file is stored.

| What it does | Why it matters |
| --- | --- |
| **Identifies files** | Each file can be found by name |
| **Records which sectors belong to each file** | A file may be spread around the disk |
| **Tracks free sectors** | Space from deleted files can be reused |
| **Avoids bad sectors** | Faulty parts of the disk are not used |
| **Controls access** | Users can be limited to certain files |
| **Follows a standard** | Disks can be moved between computers |

**Main limitation:** an operating system can read a disk only if it understands that disk's file system. Many standards exist, so disks do not work everywhere.

**Abstraction:** hard disks, SSDs and USB sticks all look the same at file level, even though the hardware differs.

### File allocation table (FAT)

A **file allocation table** is a look-up table that records the state of every sector and which file uses it. The **FAT file system** is named after it and is very widely supported.

```text
File name      Sectors used
report.doc     12, 13, 40
photo.jpg      14, 15, 16, 17
(free)         18, 19, 20 ...
```

**Weakness:** if the table is damaged, the system may not know where files are, even if their data is intact.

### Choosing a sector size

A file always uses **whole sectors**. A 4097-byte file needs two 4096-byte sectors, so almost half the space is wasted. On average, each file wastes **half a sector**.

| | Small sectors | Large sectors |
| --- | --- | --- |
| Wasted space per file | Less | More |
| Sectors to track | More | Fewer |
| Table size | Larger | Smaller |
| Best for | Many small files | A few large files, such as video |

This is the same trade-off as [page size](#large-page-tables). For calculations, see [Equations](equations.md#sectors-needed-by-a-file).

### Boot sector

The **boot sector** holds the first code needed to start loading the operating system from a disk.

- It is created when the disk is **formatted**, which prepares it for a particular file system.
- A disk needs a valid boot sector to be **bootable**.
- A **non-bootable disk** can still store files and programs. It just cannot start the computer.

**Why it matters:** if the boot sector is damaged, the computer may not start from that disk, even if the files are safe.

For the full sequence, see [boot process](../week_4_operating_system_concepts/content.md#boot-process).

### Types of file system

| File system | Mainly used with | Key points |
| --- | --- | --- |
| **FAT32** | USB sticks and shared storage | Works almost everywhere, but each file is limited to 4 GB |
| **NTFS** | Windows | Larger files and drives, with protection against data loss in a power cut |
| **APFS** | Apple devices | Apple's own file system |
| **ext2, ext3, ext4** | Linux | Several versions of the Extended File System |

They differ mainly in how they handle **metadata, permissions and file sizes**.

**Main trade-off:** compatibility against features. FAT32 suits a USB stick shared between computers. NTFS or ext4 suits a main drive that needs permissions, large files and better protection.

## Volumes and partitions

| Term | Meaning |
| --- | --- |
| **Partition** | A section of one physical drive |
| **Volume** | Storage formatted with a file system, which appears as one drive |
| **Spanned volume** | One volume that uses space on several physical drives |
| **Logical drive** | A drive as the user sees it, such as C or D |

```text
Partitioned drive                 Spanned volume

+------- Disk 1 -------+          +- Disk 2 -+   +- Disk 3 -+
| Volume A | Volume B  |          | Volume C |   | Volume C |
+----------------------+          +----------+   +----------+
One disk looks like two           Two disks look like one
```

**A volume is often just a formatted partition.** The difference is that a volume can also cover several drives.

| | Partitions | Spanned volume |
| --- | --- | --- |
| Purpose | Separate one drive into parts | Join drives into one larger space |
| Example | Windows and Linux on one disk (**dual boot**) | Two 4 TB drives used as one 8 TB volume |
| Strength | Each part can use a different file system | Large files and simple storage |
| Limitation | One part can fill up while another has space | If one drive fails, the volume may be lost |

**Neither is a backup.** All partitions on a disk are lost if that disk fails.

## Directory structure

A **directory** (or folder) is a named container for files and other directories. Most file systems arrange them as a **hierarchy**.

```text
Root
|-- OS
|-- ADMIN
|   |-- EMP      (employee records)
|   `-- ACCT     (accounts)
`-- SALES
    |-- STOCK
    `-- CUST     (customer records)
```

- **Root directory:** the top of the hierarchy, and the first place the operating system looks for files on a disk.
- **Sub-directory:** a directory inside another.

**Why use a hierarchy:** related files stay together, are easier to find, and can share access rules. Thousands of files in one place would be easy to lose or delete by mistake.

**Order of storage:** disk → partition → root directory → sub-directories → files.

### Symbolic links, virtual roots and virtual files

| Feature | What it does | Main use | Limitation |
| --- | --- | --- | --- |
| **Symbolic link** | Makes a file or directory appear in another place | Convenience | Stops working if the target moves and the link is not updated |
| **Virtual root directory** | Makes a sub-directory look like the root to a user | Security, as everything above it is hidden | Must be set up correctly for each user |
| **Virtual files** | Make files on another computer appear local | Sharing over a network | Need the network, and may be slower |
| **Hidden directory** | Cannot normally be seen | Prevents accidental changes | Weak protection by itself |

**Symbolic link example:** each accountant has an `accounts` folder that links to the real accounts directory. The files can move without the accountant noticing, as long as the link is updated.

**Virtual root example:** a web hosting customer logs in and sees only their own files.

**Key difference:** a symbolic link **adds** a route to files. A virtual root **removes** access to others.

## File attributes and permissions

**File attributes** are information stored about a file, such as when it was changed and how it may be used. This is a type of **metadata**, which means data about data.

| Attribute | Effect | Why it is used |
| --- | --- | --- |
| **Hidden** | Not normally shown | Reduces clutter and accidental changes |
| **System** | Usually only a superuser can change it | Protects the operating system |
| **Read-only** | Can be viewed, but not changed or deleted | Prevents accidental loss |
| **Executable** | Can be run as a program | Stops other files from being run by mistake |
| **Archive** | Marks files for backup | Controls which files are backed up |

Attributes differ between operating systems. They also record when a file was created, changed and last read.

### Group permissions

Linux sets **read (r)**, **write (w)** and **execute (x)** rights separately for the file's owner, its group and everyone else.

```text
-  rw-  r--  r--
|   |    |    |
|   |    |    +-- everyone else: read only
|   |    +------- group: read only
|   +------------ owner: read and write
+---------------- type: - for a file, d for a directory
```

**Example:** the HR group can read staff records, while other employees cannot.

### Ways to control access to a file

1. Make the file read-only.
2. Hide the file.
3. Hide the directory that contains it.
4. Give rights only to certain users or groups.
5. Set the user's virtual root so that the file is outside it.

**Hiding is not the same as protecting.** Some users can still display hidden files. Permissions are stronger, because the operating system checks them.

**Limitation:** a superuser can usually override permissions, and someone who removes the disk may be able to read it elsewhere. [Encryption](#file-encryption) helps with this.

## File compression

**File compression** stores the same data using less space. It works by removing **redundancy**, which means repeated or predictable data.

$$\text{Compression ratio} = \frac{\text{original size}}{\text{compressed size}}$$

A ratio above 1 means the file is smaller. See [Equations](equations.md#compression-ratio-and-space-saved).

| Benefit | Cost |
| --- | --- |
| Uses less storage | CPU time to compress and decompress |
| Less data to send over a network | Uses power |
| May load faster from a slow disk | A small error can ruin the whole file |

**How well it works depends on the data:**

- **Good:** text, simple drawings, and sensor readings that rarely change.
- **Poor:** random data, or files that are already compressed, such as JPEG.

**Errors matter more:** you can often read a plain text file with a few wrong letters. One wrong bit in a compressed file may make everything after it unreadable.

### Lossless and lossy compression

| | Lossless | Lossy |
| --- | --- | --- |
| Result | Exact original | Close to the original |
| Size | Usually larger | Usually smaller |
| Use for | Programs, documents, records | Photos, video, sound |
| Examples | ZIP, PNG | JPEG, MPEG |

**File systems must use lossless compression**, because they cannot know which data is safe to lose.

### Run-length encoding (RLE)

**Run-length encoding** replaces a run of equal values with a count and the value.

```text
Original:  1 1 1 4 2 | 8 8 8 8 8 | 6 5 5 5 5      15 bytes
RLE:       3,1  1,4  1,2  5,8  1,6  4,5           12 bytes
```

- **Works well:** few different values and long runs, such as a line drawing on white paper.
- **Works badly:** photos with many colours. With no runs, simple RLE **doubles** the size.

### Huffman compression

**Huffman compression** gives short codes to common values and longer codes to rare ones.

| Letter in EDEN | How often | Fixed code | Huffman code |
| --- | --- | --- | --- |
| E | 2 | 00 | 0 |
| D | 1 | 01 | 10 |
| N | 1 | 10 | 11 |

- Fixed codes: 4 letters × 2 bits = 8 bits
- Huffman: 0 10 0 11 = **6 bits**
- Compression ratio: 8 / 6 = 1.33

No code is the start of another, so the reader always knows where each one ends. The table of codes must also be stored, which matters for very small files.

**ZIP** often combines Huffman with **LZSS**, which replaces repeated sections with references to earlier ones.

### Automatically compressed file systems

These compress and decompress files **without the user doing anything**. This is also called **transparent compression**.

**It can make reading faster.** Fewer sectors are read, which may save more time than decompression takes.

| Best when | Worst when |
| --- | --- |
| The disk is slow | The disk is very fast |
| Files compress well | Files are already compressed |
| The CPU has spare time | The CPU is busy or runs on a small battery |

**Lightweight compression** is usually the best choice: a reasonable ratio with little CPU time. A stronger method may save only a few percent more space but take much longer.

For a worked example, see [Equations](equations.md#reading-a-compressed-file).

## File encryption

**Encryption** changes data into a form that can be read only with the correct **key**.

| Benefit | Limitation |
| --- | --- |
| Protects data on lost or stolen drives | If the key is lost, so is the data |
| Works even if the disk is moved to another computer | Uses CPU time |
| Adds to file permissions | Does not protect files while an authorised user has them open |

- **Encrypted drives** are useful for USB sticks, which are easily lost.
- **No encryption is unbreakable.** The aim is to make breaking it take too much effort.
- **It weakens with time**, as computers become faster. Long-term secrets may need to be encrypted again with a stronger method.

**Compression vs encryption:** compression saves space, but gives no real security. Encryption gives security, but saves no space. If both are used, **compress first**, because encrypted data looks random and does not compress well.

## File-system resilience

A **resilient** file system protects data when something goes wrong, such as a power cut during a write.

| Method | How it helps | Trade-off |
| --- | --- | --- |
| **Write a new copy first** | The old version is deleted only after the new one is checked | Extra space and writing |
| **Journaling** | Records changes before making them, so they can be finished or undone | Extra writing |
| **Write to disk quickly** | Less data is left only in memory or cache | Slower than waiting to write in groups |
| **Autosave** | Limits how much work a user can lose | Frequent writes |
| [RAID](../week_3_building_a_system/content.md#raid) | May survive the failure of a disk | More disks, and does not stop accidental deletion |

**Weak design:** overwriting a file directly. If power fails halfway, both the old and new versions may be lost.

**Limiting damage by programs:** a program has the same file permissions as the user who runs it. **Root control**, such as Linux's `chroot`, gives a process a [virtual root](#symbolic-links-virtual-roots-and-virtual-files), so it cannot see files outside it.

**Overall trade-off:** complete safety is slow and expensive. The right level depends on what losing data would cost. A bank needs more than a home computer.

## File formats

A **file format** defines how the data inside a file is arranged.

| Part | Purpose |
| --- | --- |
| **File extension** | Suggests the type, such as `.bmp`. It can be wrong or shared by several types |
| **Header** | Information about the file, such as its version and size |
| **Payload** | The actual data |

**Backward compatibility** means that new software can still open older files. The version number in the header makes this possible.

**Standards matter:** if developers do not follow the same definition, programs may not open each other's files.

### Text, XML and binary formats

| | Plain text | XML | Binary |
| --- | --- | --- | --- |
| People can read it | Yes | Yes | No |
| Structure | Chosen by the programmer | Labelled with **tags** | Fixed by the format |
| Size | Medium | Large | Small |
| Speed to process | Medium | Slower | Fast |
| Easy to change later | Sometimes | Yes | No |
| Examples | TXT, CSV | XLSX (XML inside) | BMP, JPEG, EXE |

**Why binary is smaller:** the number 123 needs 3 bytes as text, but only 1 byte in binary.

**ASCII** uses one byte for each character. Newer **UTF** formats support many more characters.

### File format trade-offs

The textbook stores three cars in two ways:

| | Fixed-length records | XML style |
| --- | --- | --- |
| Example | `FORD....2008..9223.5995` | `<make>FORD</make>` |
| Total size | 69 characters | 301 characters |
| Find one record | Jump straight to it | Read each record in turn |
| Add a new field | Rewrite the whole file | Add a tag |
| Longer values | Do not fit | Fit easily |
| People can read or repair it | Difficult | Easy |

**Choose fixed-length binary** for large amounts of data in a stable format, where speed matters.

**Choose XML** for sharing data between programs, or when the format is likely to change.

**For very large sets of records,** a database is better than either.

## Managing files

| | Graphical file manager | Command line |
| --- | --- | --- |
| Strength | Easy, and often has undo | Powerful, and tasks can be repeated with scripts |
| Weakness | Slow for many files | Commands must be learned, and often have no undo |

| Linux or macOS command | What it does |
| --- | --- |
| `cd folder` | Move to a directory |
| `ls` | List files |
| `cp file1 file2` | Copy a file |
| `mv file2 ../` | Move a file to the directory above |

Commands differ between operating systems.
