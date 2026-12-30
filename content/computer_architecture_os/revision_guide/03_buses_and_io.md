# 3. Buses and I/O

## Bus performance

- **Real rate = raw bandwidth × efficiency.** Every transaction has overhead.
- **Larger blocks** are more efficient, but other devices wait longer.
- **Synchronous:** one clock. Simple and fast, but every device must keep up.
- **Asynchronous:** devices signal when ready. Copes with different speeds, but each handshake adds delay.
- If bus and memory work at the same time, use the **longer** time, not the sum.

**Detail:** [Bus performance](../week_3_building_a_system/content.md#bus-performance) · [Calculations](../week_3_building_a_system/equations.md#bus-efficiency-and-transfer-rate)

## Bus structure

| | System bus | Dedicated bus |
| --- | --- | --- |
| Use | Shared by devices | One job or link |
| Strength | Cheap and flexible | Fast and predictable |
| Weakness | Devices compete | Costs more |

- **Bridges** separate buses so that they can work at the same time.
- **Buffers** let fast and slow devices work together without stalling.

**Detail:** [Bus architecture](../week_3_building_a_system/content.md#bus-architecture)

## Moving data to and from devices

| Method | How it works | Best for | Limit |
| --- | --- | --- | --- |
| **Polling** | CPU keeps checking | Very simple or predictable systems | Wastes CPU time |
| **Interrupt** | Device signals the CPU | Occasional events | Each one has a handling cost |
| **DMA** | Device moves data itself | Large blocks | Still uses the bus, and can make cached data stale |

**Disk read:** CPU starts the transfer → DMA moves the data → an interrupt says it has finished.

**Detail:** [I/O servicing](../week_3_building_a_system/content.md#io-servicing)

## Bus standards

- **PCI:** internal cards, shared bus. **PCIe:** faster point-to-point links.
- **USB:** external devices, plug-and-play, supplies power. Small packets are inefficient.
- **SATA:** ordinary drives.
- **I2C:** two wires, cheap, links chips inside a device.
- **CAN:** resists electrical noise, so it suits vehicles and factories.
- **Choose for the environment, not just the speed.** Embedded systems often need low cost and reliability more.

**Detail:** [Bus standards](../week_3_building_a_system/content.md#bus-standards)

## Peripherals

- Input devices need little bandwidth. Displays need a lot.
- **Users notice delay as well as speed**, especially with voice, touch and virtual reality.

**Detail:** [Peripherals](../week_3_building_a_system/content.md#peripherals)
