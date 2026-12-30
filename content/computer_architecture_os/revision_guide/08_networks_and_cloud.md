# 8. Networks and Cloud

## Network performance

- Nodes on a shared network **compete for bandwidth**. Headers use some of it too.
- **CSMA/CD:** listen, send, detect collisions, wait a random time, retry. Collisions rise sharply when busy.
- **Large packets** are efficient. **Small packets** give less delay.

| Device | Job |
| --- | --- |
| **Hub** | Copies data to everyone |
| **Bridge** | Joins two segments, passing data across only when needed |
| **Switch** | Joins many segments, sending data only where needed |
| **Router** | Connects networks and chooses a path |

- **Bridge limit:** traffic that crosses uses both segments. If all of it crosses, nothing is gained.
- **Static routing** is simple. **Dynamic** avoids failed links, but uses some bandwidth.

**Detail:** [Network devices](../week_6_computer_networks/content.md#network-devices) · [Bridge calculation](../week_6_computer_networks/equations.md#capacity-with-a-bridge) · [Ethernet](../week_3_building_a_system/content.md#ethernet-and-csmacd)

## Layers

- **OSI, 7 to 1:** Application, Presentation, Session, Transport, Network, Data link, Physical.
- **Key places:** TCP is layer 4, IP is layer 3, Ethernet and CRC are layer 2.
- **TCP/IP** has four layers and is what the internet uses. OSI is best for learning and finding faults.
- **Why layers help:** each hides its details, so one can change without changing the rest.
- **Encapsulation:** data goes in a packet, which goes in a frame. Routers replace the frame, not the final address.
- **TCP** sends lost data again. **UDP** does not, so it has less delay.

**Detail:** [OSI model](../week_6_computer_networks/content.md#osi-reference-model) · [TCP/IP](../week_6_computer_networks/content.md#tcpip-model)

## Addresses

- **MAC address:** set by the manufacturer. **IP address:** given by the network.
- **IPv4:** 32 bits, about 4.3 billion addresses. **IPv6:** 128 bits.
- **Private addresses** can be reused in different local networks.
- **DNS** converts names into IP addresses, so a site can move without changing its name.
- **IP address finds the computer. Port finds the process.** Web is port 80, email is 25.
- **Socket:** what a program uses to send and receive data.

**Detail:** [Network addresses](../week_6_computer_networks/content.md#network-addresses) · [Ports and sockets](../week_6_computer_networks/content.md#ports-and-sockets)

## Client-server and distributed systems

- A **client** requests, and a **server** responds. Both are **processes**, not machines.
- **Web-based client:** nothing to install, and updates are made on the server.
- **Distributed systems** can scale and survive failures, but one shared database can still stop everything.

**Detail:** [Client-server](../week_6_computer_networks/content.md#client-server-model) · [Distributed systems](../week_6_computer_networks/content.md#distributed-systems)

## Cloud and virtualisation

| | In-house | Cloud |
| --- | --- | --- |
| Cost | High at the start | Pay for use |
| Scaling | Slow | Quick |
| Control | Full | Limited |
| Best for | Steady demand, sensitive data | Changing demand, small organisations |

- **Cloud risks:** internet failure, vendor lock-in, privacy and rising costs.
- **Cloud is not always cheaper.** Owning can cost less for steady, long-term use.
- **Hypervisor:** creates virtual machines and shares the hardware.
- **Native** runs on the hardware, so it is faster. **Hosted** runs on an OS, so it is easier to set up.
- **Shared risk:** if one physical server fails, all its virtual machines stop.

**Detail:** [Cloud computing](../week_6_computer_networks/content.md#cloud-computing) · [Virtualisation](../week_6_computer_networks/content.md#virtualisation)
