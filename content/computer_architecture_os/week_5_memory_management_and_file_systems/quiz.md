# Week 5 - Quiz Questions

Questions set by the module, with the correct answers only.

## Memory Management Concepts Check (5.2.4)

### What is physical memory, and why does it restrict a computer?

It is the memory made from actual chips. Its size is fixed by the chips installed, which limits how many applications can run at once.

### What is virtual memory?

A memory space that extends onto disk. It appears much larger than physical memory, so more applications can run at once. Applications do not notice the difference, because they see memory only through the operating system.

### What is thrashing, and why is it undesirable?

Applications repeatedly swap memory to and from disk. Disk access is slow, so less time is left for useful work. Having enough physical memory for the main applications reduces it.

## File Systems Knowledge Check (5.3.3)

### What do items A to E represent on these four disks, and what is special about disk 4?

```text
Disk 1: | A | B |
Disk 2: | C | D |
Disk 3: | C | unused |
Disk 4: | E | Boot |
```

- **Disk 1** has two partitions, which appear as drives A and B. It has no free space.
- **Disk 2** has one partition for drive D and one for drive C.
- **Disk 3** has the rest of drive C, plus unused space that could become another partition.
- **Drive C** is a spanned volume, because it uses partitions on disks 2 and 3.
- **Disk 4** has a partition for drive E and a boot partition. It is the bootable disk that starts the system.

### How can an operating system or file system control access to a file?

- Make it read-only.
- Make it hidden.
- Hide the directory that contains it.
- Give permissions to a particular user group.
- Set a user's virtual root directory so that the file is outside their view.

### What are a root directory and a symbolic link?

The root directory is the top directory on a disk or logical disk, and contains all the others. A symbolic link makes a file or directory appear in one place when it is really stored in another, usually for convenience.

## File Systems and Storage Structures (5.3.4)

### What is the main purpose of a file system?

To organise and manage data on storage devices.

### What is stored in the boot sector?

The initial code needed to start the operating system.

### How are volumes and partitions related?

A volume is a partition that has been formatted with a file system. The textbook adds that a volume can also span several drives.

### What is the role of the root directory?

It is the entry point of the directory hierarchy.

## File Systems and Compression (5.4.3)

### What is Huffman compression?

It replaces frequent data with shorter codes and infrequent data with longer codes.

### What is different about an automatically compressed file system?

It compresses files transparently, without the user doing anything.

### NTFS, ext4, FAT32 and JPEG: which is not a file system?

JPEG. It is an image file format.

### Why might a file system compress files automatically?

To save disk space and improve storage efficiency.

## Week 5 Review (5.6)

### What is the purpose of memory management in an operating system?

To allocate memory to programs and make sure it is accessed safely.

### What is the main performance drawback of virtual memory paging?

Page faults, which delay access to data.

### How do privileges and restrictions protect the system?

They isolate user processes and limit access to sensitive resources.

### How do message queues differ from pipes?

Message queues send structured messages, while pipes send a stream of bytes.

### What is an example of a "special file"?

A symbolic link that points to another file.

### What does the "read-only" attribute mean?

The file can be viewed but not modified.

### What is a key difference between FAT32, NTFS and ext4?

How they manage metadata, permissions and file sizes.

### A 20,000-byte file is compressed to 5000 bytes. What is the compression ratio?

**4.** 20,000 / 5000 = 4.

### Why is file encryption needed?

It protects sensitive data from unauthorised access.

### How do file formats and encodings affect performance?

Efficient formats use less storage and are faster to process.
