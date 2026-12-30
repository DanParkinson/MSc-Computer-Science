# Week 2 - Quiz Questions

Questions set by the module, with the correct answers only.

## Computer Memory Fundamentals (2.2.2)

### Which memory protocol allows consecutive locations to be accessed in quick succession?

Burst mode.

### Why is fast page mode (FPM) memory considered faster than earlier DRAM types?

It allows multiple columns to be addressed in turn while keeping the row address constant.

### What does "cycle time" refer to in memory performance?

The time taken for a memory device to complete a memory access and be ready for the next transaction.

### Which of these memory types are non-volatile: PROM, DRAM, SRAM, EPROM?

PROM and EPROM.

## Memory Calculations (2.3.4)

### In a two-level cache hierarchy, how are the levels identified?

Level 1 (L1) and Level 2 (L2) cache.

### How does the Least Frequently Used (LFU) cache policy work?

The least often used data is replaced by the new data, and the tally of usage is updated.

### A memory has an access time of 3 cycles, no recovery cycles, and RAS and CAS of 1 cycle each. What is the average read time?

5 clock cycles (1 + 1 + 3).

### A memory has an average read time of 5 cycles, a 1 GHz clock and a 16-bit data width. What is the data transfer rate?

3.2 Gbps (1 GHz / 5 × 16 bits).

## Week 2 Review (2.6)

### Which memory type has its contents permanently fixed during manufacturing?

ROM.

### Cache read time is 1 cycle, main memory read time is 6 cycles and the hit rate is 75%. What are the average and worst-case read times?

Average = 2.5 cycles: (0.75 × 1) + (0.25 × 7). Worst case = 7 cycles: 1 + 6.

### Which non-volatile memory can be reprogrammed electrically, so it suits configuration data that may need updating?

EAROM.

### A cache holds 16 KB with 64-byte blocks. How many blocks can it hold?

256 (16 × 1024 / 64).

### An on-chip cache has a 90% hit rate and a 1-cycle lookup on every access. A miss then takes 3.5 cycles in external memory. What is the average read time?

1.35 cycles: 1 + (0.1 × 3.5).

### L1 and L2 hit rates are 95% and 98%. What percentage of accesses reach main memory?

0.1% (0.05 × 0.02 = 0.001).

### How much memory can 16 address lines reach?

64 KB, with one byte per address.

### ROM is 0000H-3FFFH, RAM is 4000H-7FFFH and I/O is 8000H-8FFFH. Which of 5000H, 7FFFH, 3FFFH and 4000H are in RAM?

5000H, 7FFFH and 4000H.

### A memory module has 4 chips, each 8K × 8. How many address lines are needed for the entire memory?

15 (4 × 8K = 32K = 2¹⁵ locations).

### What is the maximum memory for a 20-bit address bus?

1 MB, with one byte per address.
