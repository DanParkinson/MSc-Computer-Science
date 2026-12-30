# Revision Guide

The main things to know, by topic. Learn from these pages, then follow **Detail** links for full notes.

| Topic | Covers |
| --- | --- |
| [1. Processors and performance](01_processors_and_performance.md) | Von Neumann, pipelining, power, Amdahl's Law, types of computer |
| [2. Memory and cache](02_memory_and_cache.md) | Hierarchy, AMAT, mapping, memory maps, ECC |
| [3. Buses and I/O](03_buses_and_io.md) | Bus efficiency, polling, interrupts, DMA, bus standards |
| [4. Storage](04_storage.md) | Disks, SSDs, RAID |
| [5. Operating systems and scheduling](05_operating_systems_and_scheduling.md) | Kernel, exceptions, round-robin, threads, multicore |
| [6. Memory management](06_memory_management.md) | Virtual memory, paging, protection, IPC |
| [7. File systems](07_file_systems.md) | FAT, sectors, permissions, compression, encryption |
| [8. Networks and cloud](08_networks_and_cloud.md) | Devices, OSI, addresses, client-server, virtualisation |
| [9. Security](09_security.md) | Viruses, architectural exploits, firewalls, buffer overflow |
| [10. Resilience and safety](10_resilience_and_safety.md) | Redundancy, parity, UPS, graceful degradation |
| [Formulas](formulas.md) | The main formulas on one page |

For exam technique and worked practice questions, see [Practice exam](../practice_exam.md).

## Ideas that link the topics

Use these to add depth to "critically evaluate" answers.

- **Fast is small and expensive.** Registers, cache, RAM and disk form layers. Locality makes this work.
- **Doing more at once has limits.** Pipelines, cores and buses all gain from parallel work. Shared resources and serial code limit them.
- **Overhead is spread over useful work.** Larger bus blocks, packets and time slices are more efficient, but make others wait longer.
- **Copies go out of date.** Caches, DMA and shared memory all need coherency.
- **Abstraction hides detail.** Drivers, virtual memory, OSI layers and virtual machines are simpler to use, but add overhead.
- **Isolation protects.** Processes, kernel mode and virtual machines limit damage, but make sharing harder.
- **Fast is not the same as predictable.** Caches, yielding and Ethernet improve typical speed, but make timing vary. This matters in real-time systems.
- **Fixing one bottleneck reveals the next.** Improving one part does not speed up the whole system by the same amount.
