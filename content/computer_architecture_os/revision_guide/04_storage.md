# 4. Storage

## Hard disk drives (HDDs)

- **Read time = seek + rotational latency + transfer time.**
- **Seek:** move the head to the track. **Rotational latency:** wait for the sector.
- **Average latency is half a turn.** The worst case is a full turn.
- Random access is slow because seek and latency repeat for each request.
- **Fragmentation** splits a file up, which adds seeks and waits.

**Why real speed differs from the calculation:** seek and rotational delay, fragmentation, outer tracks holding more data, controller overheads and competing requests. A disk cache can make it faster.

**Three terms to keep separate:**

- **Rotational period:** time for one full turn.
- **Average rotational latency:** half of that.
- **Sustained transfer rate:** speed over a long read, including real overheads.

**Detail:** [Hard disk drives](../week_3_building_a_system/content.md#hard-disk-drives) · [Model essay](../week_3_building_a_system/example_answers.md#magnetic-disk-essay-practice-exam)

## Solid state drives (SSDs)

| | SSD | HDD |
| --- | --- | --- |
| Random access | Very fast | Slow |
| Moving parts | None | Yes |
| Cost per byte | Higher | Lower |
| Main weakness | Cells wear out after many writes | Seek and rotation delays |
| Best for | System drives, databases | Large files, backups |

- **Small writes are costly**, because flash is erased in large blocks.
- **Wear-levelling** spreads writes. **Spare space** and **TRIM** help to keep writes fast.

**Detail:** [Solid state drives](../week_3_building_a_system/content.md#solid-state-drives)

## RAID

| Level | Method | Survives | Main trade-off |
| --- | --- | --- | --- |
| **0** | Striping | No failures | Fast, but one failure loses everything |
| **1** | Mirroring | One disk per pair | Simple recovery, but half the space |
| **5** | Parity spread over disks | One disk | Good use of space, but slow small writes |
| **6** | Two sets of parity | Two disks | Safest, but slowest writes |

- **RAID 5 write penalty:** a small write needs two reads and two writes.
- **RAID is not a backup.** Deleted or corrupted files are lost on every copy.

**Detail:** [RAID](../week_3_building_a_system/content.md#raid) · [RAID capacity](../week_3_building_a_system/equations.md#raid-capacity)
