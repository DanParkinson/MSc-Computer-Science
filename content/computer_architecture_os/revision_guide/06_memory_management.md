# 6. Memory Management

## Virtual memory

- Each process has its own address space. Pages move between RAM and disk.
- **Benefits:** programs can be larger than RAM, and processes are kept apart.
- **Cost:** disk is far slower than RAM.

**Page fault:**

1. The needed page is not in RAM, so the hardware interrupts the program.
2. The OS finds it on disk and makes space if needed.
3. It loads the page and updates the page table.
4. The same instruction runs again.

- **Demand paging:** load a page only when it is needed.
- **Thrashing:** more time is spent moving pages than doing useful work. Add RAM or run fewer programs.
- **LRU** is a good way to choose which page to remove, but exact LRU is hard to implement.

**Detail:** [Virtual memory](../week_5_memory_management_and_file_systems/content.md#virtual-memory)

## Paging

- **Page:** block of virtual memory. **Frame:** the same size block of physical memory.
- **Translation:** page number → frame number. **The offset does not change.**
- **TLB:** a cache of recent translations. It avoids an extra memory read.
- **Small pages** waste less space, but need a larger page table.
- **Large page tables** can be split into two levels, or inverted (one entry per frame).

**Detail:** [Paging](../week_5_memory_management_and_file_systems/content.md#paging) · [Translating an address](../week_5_memory_management_and_file_systems/equations.md#translating-a-paged-address)

## Other ways to manage memory

| Method | Strength | Weakness |
| --- | --- | --- |
| Fixed partitions | Simple | Wasted space **inside** each one |
| Variable partitions | Fit each process | Gaps **between** them |
| Swapping | Frees memory | Moves whole processes |
| Paging | Uses scattered memory | Page tables and translation |

- **Static allocation** is fixed at the start. **Dynamic** changes while the program runs.
- **Memory leak:** memory is not released after use.

**Detail:** [Swapping and partitioning](../week_5_memory_management_and_file_systems/content.md#swapping-and-partitioning) · [Memory allocation](../week_5_memory_management_and_file_systems/content.md#memory-allocation)

## Protection

- A process can reach only its own memory. This gives **reliability, privacy and security**.
- Programs must ask the kernel for protected resources.
- **Trade-off:** isolation makes sharing harder, so processes need IPC.

**Detail:** [Memory protection](../week_5_memory_management_and_file_systems/content.md#memory-protection)

## Inter-process communication (IPC)

| Method | Best for | Main risk |
| --- | --- | --- |
| **Pipe** | Simple stream between two processes | Hard to manage many |
| **Message queue** | Many processes, separate messages | Overhead for large data |
| **Shared memory** | Large data, fastest | Race conditions |

**Detail:** [IPC](../week_5_memory_management_and_file_systems/content.md#inter-process-communication-ipc)
