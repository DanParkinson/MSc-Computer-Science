# Week 6 - Computer Networks

**Other files:** [Key takeaways](key_takeaways.md) · [Equations](equations.md) · [Example answers](example_answers.md) · [Quiz](quiz.md) · [Practice exam](../practice_exam.md)

For Ethernet collisions, WiFi and packet size, see [Week 3 networks](../week_3_building_a_system/content.md#networks).

## Contents

- **[Network performance](#network-performance)**: [Network segments](#network-segments)
- **[Network devices](#network-devices)**: [Bridges](#bridges) · [Switches](#switches) · [Choosing a device](#choosing-a-device)
- **[Routing](#routing)**: [Static vs dynamic](#static-vs-dynamic-routing)
- **[OSI reference model](#osi-reference-model)**: [Why layers help](#why-layers-help)
- **[TCP/IP model](#tcpip-model)**: [OSI vs TCP/IP](#osi-vs-tcpip) · [IP, TCP and UDP](#ip-tcp-and-udp)
- **[How data travels across networks](#how-data-travels-across-networks)**: [Encapsulation](#encapsulation) · [Reliability](#reliability)
- **[Network addresses](#network-addresses)**: [MAC and IP addresses](#mac-and-ip-addresses) · [IPv4 and IPv6](#ipv4-and-ipv6) · [Private addresses and DHCP](#private-addresses-and-dhcp)
- **[Domain names and DNS](#domain-names-and-dns)**
- **[Ports and sockets](#ports-and-sockets)**: [Sockets interface](#sockets-interface) · [Finding network problems](#finding-network-problems)
- **[Network services](#network-services)**
- **[Network security](#network-security)**
- **[Client-server model](#client-server-model)**
- **[Distributed systems](#distributed-systems)**: [Custom client vs web-based client](#custom-client-vs-web-based-client)
- **[Cloud computing](#cloud-computing)**: [Cloud vs in-house](#cloud-vs-in-house) · [Risks of using the cloud](#risks-of-using-the-cloud) · [Compute servers](#compute-servers) · [Computing clusters](#computing-clusters)
- **[Virtualisation](#virtualisation)**: [Native and hosted virtualisation](#native-and-hosted-virtualisation) · [Local virtualisation](#local-virtualisation) · [Using a remote virtual machine](#using-a-remote-virtual-machine)
- **[Types of network](#types-of-network)**

## Network performance

A **computer network** is a group of computers and devices connected to share data and resources. Each device on it is called a **node** or **host**.

| Term | Meaning |
| --- | --- |
| **Raw bandwidth** | The most data the connection can carry each second |
| **Useful bandwidth** | What is left for real data after headers and other overhead |
| **Latency** | The delay before data arrives |
| **Traffic volume** | How much data is actually being sent |
| **Quality of service (QoS)** | The level of performance that users need, such as smooth video |

**The main problem: sharing.** On a simple network, all nodes use the same cable or wireless channel. As more nodes join, each gets less bandwidth.

**Example:** on a 100 Mbit/s network, two nodes stream video at 98 Mbit/s. The others share only 2 Mbit/s. They also collide more often and wait longer to send.

**Limitation:** a single shared network has poor **scalability**, meaning that it does not work well as it grows.

| Solution | How it helps | Trade-off |
| --- | --- | --- |
| **Faster network** | More bandwidth for everyone | May need rewiring, which is expensive |
| **Bridge** | Splits the network in two | Little help if most traffic crosses it |
| **Switch** | Splits it into many parts | Extra cost, and a failure affects many nodes |

### Network segments

A **segment** is a part of a network whose nodes share the same bandwidth. Traffic that stays inside one segment does not slow the others.

**Design rule:** put nodes that communicate often in the same segment.

For calculations, see [Equations](equations.md#capacity-with-a-bridge).

## Network devices

| Device | What it does | Filters traffic? |
| --- | --- | --- |
| **Hub** | Copies everything it receives to all other ports | No |
| **Bridge** | Joins two segments, and passes data across only when needed | Yes |
| **Switch** | Joins many segments, and sends data only to the right one | Yes |
| **Router** | Connects different networks, such as a local network to the internet | Yes, and it chooses the path |

A **port** here means a physical connection on the device.

### Bridges

A **bridge** can join two networks, or split one busy network into two segments.

```text
     Segment 1                    Segment 2
 [2237]   [5318]               [9920]   [9921]
    |        |                    |        |
 ---+--------+----- [ BRIDGE ] ---+--------+---
```

- **2237 to 5318:** stays in segment 1.
- **2237 to 9920:** crosses the bridge.

**Filtering** means that the bridge blocks data which does not need to cross. The bridge learns which nodes are on each side.

**Why it helps:** both segments can carry data at the same time. Two 100 Mbit/s segments give up to 200 Mbit/s in total.

**Limitations:**

- Traffic that crosses uses bandwidth on **both** segments, so the total is lower.
- One pair of nodes still cannot go faster than 100 Mbit/s.
- If all traffic crosses, there is no gain.

### Switches

A **switch** is like a bridge with more ports. It uses a table of addresses to send data only to the segment that contains the destination.

```text
 Segment 1 ---+          +--- Segment 2
              |          |
              [  SWITCH  ]
              |          |
 Segment 3 ---+          +--- Segment 4
```

**Benefits over a shared network:**

- Segments that are not involved keep all their bandwidth.
- Several transfers can happen at the same time.
- Fewer collisions, because fewer nodes share each segment.
- Extra links between switches can provide another path if one fails.

**Limitations:** higher cost, more complex, and the switch can become a bottleneck or a single point of failure.

**Types of transmission:**

| Type | Sent to |
| --- | --- |
| **Unicast** | One node |
| **Multicast** | A selected group, using a special multicast address |
| **Broadcast** | Every node |

**Multicast example:** one video stream is sent to several classrooms. The sender transmits it once instead of once for each room.

### Choosing a device

| Situation | Best choice | Why |
| --- | --- | --- |
| A few devices with little traffic | Shared network | Cheapest and simplest |
| Two busy groups that rarely communicate | Bridge | Each group gets its own bandwidth |
| Many devices or groups | Switch | Sends data only where needed |
| Connecting to the internet | Router | Joins different types of network |

## Routing

**Routing** chooses the path that data takes from its source to its destination.

A **router** reads the destination address in each packet, looks it up in a **routing table**, and sends it towards the right network.

**Bridge or switch vs router:** bridges and switches direct data inside a local network. A router connects separate networks, even if they use different technology.

### Static vs dynamic routing

| | Static | Dynamic (adaptive) |
| --- | --- | --- |
| How it works | Fixed rules | Routers share information and change paths |
| Speed of decision | Fast and predictable | More work |
| If a link fails | Cannot adapt | Can use another path |
| If a link is busy | Keeps using it | Can choose a quieter one |
| Overhead | None | Update messages use some bandwidth |
| Best for | Small, stable networks | Large networks, such as the internet |

**Example:** a slower route may be better if the faster one is very busy.

## OSI reference model

The **Open Systems Interconnection (OSI) model** divides networking into **seven layers**. Each layer has its own job and hides its details from the layer above.

| | Layer | Job | Example |
| --- | --- | --- | --- |
| 7 | **Application** | The software that the user interacts with | Chat app, web browser |
| 6 | **Presentation** | Converts data between network and application formats | Text encoding |
| 5 | **Session** | Manages a set of related exchanges | Keeping a login session open |
| 4 | **Transport** | Reliable delivery, and many data flows at once | TCP |
| 3 | **Network** | Addresses and routing between networks | IP, routers |
| 2 | **Data link** | Arranges data into frames and checks for errors | Ethernet frame with CRC, switches |
| 1 | **Physical** | Sends bits as signals | Cables, voltages, encoding circuits |

**Memory aid, from 7 to 1:** **A**ll **P**eople **S**eem **T**o **N**eed **D**ata **P**rocessing.

### Why layers help

| Benefit | Why |
| --- | --- |
| **Simpler programs** | An application can use a network without knowing how it works |
| **Fewer errors to handle** | Lower layers detect errors and send data again |
| **Hardware independence** | The same program works over cable or WiFi |
| **Easier to change** | One layer can be replaced without rewriting the others |

**Costs:** each layer adds headers and processing. Strict layers can also repeat work, such as error checks, so real systems often combine some.

This is the same idea as [abstraction in an operating system](../week_4_operating_system_concepts/content.md#abstraction).

## TCP/IP model

**TCP/IP** is the set of rules used by the internet. Its model has **four layers**.

```text
OSI                          TCP/IP
7 Application  \
6 Presentation  >----------> Application
5 Session      /
4 Transport    ------------> Transport
3 Network      ------------> Internet
2 Data link    \
1 Physical     /-----------> Data link
```

The lowest layer is also called the link or network access layer. Some versions show five layers.

### OSI vs TCP/IP

| | OSI | TCP/IP |
| --- | --- | --- |
| Layers | 7 | 4 |
| Purpose | A reference for describing networks | A practical system in use |
| Strength | Clear, separate jobs | Simpler, and widely supported |
| Weakness | Rarely built exactly as described | Combines jobs, so it is less precise |
| Best for | Learning, design and finding faults | Building real networks |

**Why the difference matters:** a real program does not need separate code for all seven layers. OSI is still useful for saying where a fault is, such as "a physical layer problem".

### IP, TCP and UDP

| | IP | TCP | UDP |
| --- | --- | --- | --- |
| Connects | One host to another | One process to another | One process to another |
| Reliable? | No | Yes, lost data is sent again | No |
| Trade-off | Simple, but data may be lost | More overhead and delay | Fast, but data may be lost |
| Good for | Used by both of the others | Web pages, email, files | Live voice, games |

- **TCP:** Transmission Control Protocol.
- **IP:** Internet Protocol.
- **UDP:** User Datagram Protocol.

## How data travels across networks

To a computer, a network is another **I/O device**. The network adapter normally moves data to and from memory using [DMA](../week_3_building_a_system/content.md#direct-memory-access-dma).

An **internet protocol** lets different types of network work together. It provides:

1. **A naming scheme:** every host has an address in the same format.
2. **A delivery method:** data is sent in standard packets.

### Encapsulation

**Encapsulation** means putting data inside a packet, and that packet inside a frame. Each adds its own header.

```text
Host A on LAN 1:  [ LAN 1 header | packet header | data ]
                         |
Router:           removes LAN 1 header, checks its routing table,
                  adds LAN 2 header
                         |
Host B on LAN 2:  [ LAN 2 header | packet header | data ]
```

1. The program uses a [system call](../week_4_operating_system_concepts/content.md#system-calls) to pass its data to the kernel.
2. The kernel adds the packet header and frame header.
3. The network adapter sends the frame.
4. The router replaces the frame header and sends the frame onto the next network.
5. Host B removes the headers and passes the data to the receiving program.

| | Packet header | Frame header |
| --- | --- | --- |
| Addressed to | The final host | The next device on this network |
| At a router | Final address stays the same | Replaced |

### Reliability

| Problem | Solution | Cost |
| --- | --- | --- |
| **Damaged bits** | An error check, such as a **CRC** | Extra bits in each frame |
| **Lost packet** | TCP sends it again | Delay and extra traffic |
| **Broken link** | Dynamic routing finds another path | Update messages |
| **Too much traffic** | More segments or bandwidth | Hardware |

**Error detection is not correction.** A CRC shows that data is damaged. It must then be sent again.

## Network addresses

Every device on a network needs a **unique address**, so that data reaches the right place.

### MAC and IP addresses

| | MAC address | IP address |
| --- | --- | --- |
| Identifies | A network adapter | A device's place on a network |
| Given by | The manufacturer | The network, or a network engineer |
| Changes? | Normally permanent | Can change |
| Used for | Delivery inside a local network | Delivery between networks |
| Size | 48 bits, as 6 pairs of hex digits | IPv4: 32 bits. IPv6: 128 bits |

**Why both are needed:** the IP address gets data to the right network. The MAC address then gets it to the right device on that network.

**Limitation:** a MAC address can be faked, so it does not prove who is using a device.

### IPv4 and IPv6

| | IPv4 | IPv6 |
| --- | --- | --- |
| Size | 32 bits | 128 bits |
| Addresses | About 4.3 billion | About $3.4 \times 10^{38}$ |
| Main problem | Not enough for every device | Many older systems must still support IPv4 |

An IPv4 address has four numbers from **0 to 255**, such as `192.168.0.46`. This is called **dotted-decimal notation**.

**Avoid leading zeros.** Some software reads a number that starts with 0 as **octal** (base 8). `192.168.0.046` could then mean `192.168.0.38`.

For calculations, see [Equations](equations.md#number-of-addresses).

### Private addresses and DHCP

**Private addresses** work only inside a local network. Different organisations can use the same ones, which saves public addresses.

| Range | Common use |
| --- | --- |
| `10.X.X.X` | Large organisations |
| `172.16.X.X` | Medium networks |
| `192.168.X.X` | Homes and small offices |

These are the ranges in the textbook. The full standard range for the second row is `172.16.X.X` to `172.31.X.X`.

**DHCP** (Dynamic Host Configuration Protocol) gives a device an IP address automatically when it joins a network.

- **Benefit:** no manual set-up, and addresses can be reused.
- **Limitation:** a device's address may change. Servers and printers are often given a fixed one.

**`127.0.0.1`**, also called `localhost`, always means "this computer". It is useful for testing.

## Domain names and DNS

A **domain name** is an easy-to-remember name for an internet address, such as `www.example.com`.

The **Domain Name System (DNS)** is a worldwide database that converts names into IP addresses.

```text
1. User types www.example.com
2. Browser asks a DNS server for the IP address
3. DNS server returns the address
4. Browser connects to that address
```

| Benefit | Why |
| --- | --- |
| **Easy for people** | Names are easier to remember than numbers |
| **Flexible** | A website can move to a new server by updating DNS. Users notice nothing |
| **Shares work** | One name can have several IP addresses, so requests are spread over several servers |
| **Efficient use** | Several names can share one IP address |

**Domain names form a hierarchy**, read from right to left:

```text
www . cs . example . com
 |     |      |       +-- first level
 |     |      +---------- second level: registered by an organisation
 |     +----------------- subdomain: created by that organisation
 +----------------------- host
```

**Limitations:** if DNS fails, users cannot reach a site by name, even if its server works. The look-up adds a short delay, and a false DNS answer could send users to a harmful site.

## Ports and sockets

An IP address finds the **computer**. A **port** number finds the **process** on it.

| Term | Meaning |
| --- | --- |
| **Port** | A 16-bit number that identifies a process or service |
| **Socket** | One end of a connection |
| **Socket address** | IP address and port, such as `208.216.181.15:80` |
| **Socket pair** | The socket addresses at both ends. This uniquely identifies the connection |

```text
Client process                              Server process
128.2.194.242:51213  <----------------->  208.216.181.15:80
        ^                                         ^
temporary port, chosen by the OS         well-known port for web
```

**Why ports are needed:** a computer may run a browser, an email program and a video call at once. The IP address alone does not show which one should receive the data.

| Port range | Use |
| --- | --- |
| **0-1023** | Reserved for well-known services |
| **1024-65535** | Given to other processes by the operating system |

- **Server:** uses a known port, so that clients can find it. Web is **80** and email is **25**.
- **Client:** gets a temporary (**ephemeral**) port automatically.

These are software ports. They are not the physical ports on a switch.

### Sockets interface

The **sockets interface** is the standard set of functions that programs use to send and receive data over a network.

- Its functions are usually [system calls](../week_4_operating_system_concepts/content.md#system-calls), so the kernel handles TCP/IP.
- Programs need not know what type of network is used.
- A connection works in **both directions** and delivers bytes **in order**.

A connection is similar to a [pipe](../week_5_memory_management_and_file_systems/content.md#pipes), but works between processes on different computers.

### Finding network problems

| Check | Command | What it shows |
| --- | --- | --- |
| Active connections | `netstat` | Local and remote addresses, and the state of each connection |
| Connections as numbers | `netstat -n` | IP addresses and ports without names |
| Network adapter | `netstat -e` | Errors and discarded packets |
| DNS | `nslookup` | The IP address for a name |

**Work in order:** Does the name convert to an IP address? Can the computer be reached? Is the right port in use?

## Network services

A **network service** is a program that provides something over a network, such as email or web pages. It uses an agreed **protocol**, which is a set of rules for communication.

| Protocol | Used for |
| --- | --- |
| **HTTP** | Web pages |
| **SSH** | Logging in to a remote computer and running commands |
| **FTP** | Transferring files |
| **SMTP** | Sending email |
| **POP** | Collecting email from a server |
| **X11** | Showing windows from a program that runs on another computer |

## Network security

Security can be added at **several layers**.

| Method | What it protects | Limitation |
| --- | --- | --- |
| **End-to-end encryption** (application layer) | Data all the way from sender to receiver | Addresses may still be visible |
| **Link encryption** (data link layer) | Everything sent over one link, such as WiFi | Data may be readable by devices between links |

**Use both:** link encryption protects the local network, while end-to-end encryption protects the whole journey.

**Network structure matters too:**

- A **hub** sends every frame to every node, so others can read it.
- A **switch** normally sends data only where it is needed. This reduces the risk but is not full protection.

**Trade-off:** encryption uses processing time and adds complexity, but the risk of leaving private data exposed is usually greater.

## Client-server model

In the **client-server model**, a **client** asks for a service and a **server** provides it. Email, web browsing and many games use this model.

```text
        1. request
Client -----------> Server ----> 2. uses its resource
       <-----------              (such as a file)
        3. response
4. uses the result
```

**Clients and servers are processes, not machines.** One computer can run several of each. Both can even be on the same computer.

| Benefit | Limitation |
| --- | --- |
| Data and updates are managed in one place | If the server fails, all clients are affected |
| Many clients share one resource | Many clients can overload the server |
| Clients can be simple and cheap | Depends on the network |
| Access can be controlled centrally | The server is an attractive target for attack |

**Ways to reduce the limits:** use several servers, keep backups, and store common data closer to users.

## Distributed systems

A **distributed system** divides the work of one application between two or more computers.

| Benefit | Limitation |
| --- | --- |
| **Scalable:** add more computers as demand grows | More complex to design and test |
| **Reliable:** others can continue if one fails | Copies of data must be kept the same |
| **Remote access:** resources can be used from anywhere | Depends on the network, which adds delay |
| **Shared resources:** less duplicated equipment | More places to attack |

**It is not automatically reliable.** If every request depends on one database, the whole system still stops when that database fails.

For the number of servers needed, see [Equations](equations.md#servers-needed-for-a-load).

### Custom client vs web-based client

The textbook compares two ways to control home heating from work.

```text
Custom:    [ special client app ] --- SSH ---> [ special server program ] --> heating
Web-based: [ any web browser ]   --- HTTP ---> [ web server + program ]   --> heating
```

| | Custom client | Web-based |
| --- | --- | --- |
| Software on the user's device | Must be installed | Only a browser |
| Updates | May be needed on both sides | On the server only |
| Devices | Those with the app | Almost any, including phones |
| Going back to an old version | Slow | Quick |
| Processing | Can be shared by the client | Mostly on the server |
| Best for | Special features, or working offline | Many users and frequent updates |

**Languages:** **JavaScript** runs in the browser and makes pages interactive. A language such as **Perl** runs on the server and handles requests.

**Main trade-off:** a web-based system is easier to maintain, but puts more work on the server and needs a constant connection.

## Cloud computing

**Cloud computing** means renting remote computing resources over a network instead of owning them.

| Type | What it provides |
| --- | --- |
| **Cloud storage** | Space to store and back up data |
| **Cloud compute** | Processing power that can grow or shrink with demand |
| **Hybrid** | In the textbook, storage and compute used together |

**Public cloud** is shared by many customers. A **private cloud** is used by one organisation. Outside this module, **hybrid cloud** usually means using public and private together, so check how a question uses it.

### Cloud vs in-house

**In-house infrastructure** means that an organisation buys, houses and maintains its own servers.

| | In-house | Cloud |
| --- | --- | --- |
| Starting cost | High, as hardware is bought first | Low |
| Running cost | Staff, power and repairs | Rental, which may be higher day to day |
| Scalability | Slow, as new hardware is needed | Quick, and can shrink again |
| Paying for unused capacity | Common | Less, as you pay for what you use |
| Maintenance and backups | Your own staff | Mostly the provider |
| If a server fails | You need a spare | Another machine takes over |
| Location | Best near the office | Anywhere with a good connection |
| Control | Full | Limited by the provider |
| Without internet | Local work can continue | Service cannot be reached |

**Choose cloud when** demand changes a lot, the organisation is small or staff work in many places.

**Choose in-house when** demand is steady, data must stay on site, or very low delay is needed.

**A mix is often best:** keep steady or sensitive work in-house, and rent extra power for busy periods.

To compare costs, see [Equations](equations.md#cloud-break-even-point).

### Risks of using the cloud

| Risk | Way to reduce it | Trade-off |
| --- | --- | --- |
| **Internet failure** | Second connection, or local copies | Extra cost |
| **Provider failure** | Backups with another provider | More to manage |
| **Vendor lock-in:** hard to move elsewhere | Use common formats and standards | May lose special features |
| **Data privacy** | Encryption, access control, chosen storage country | Extra work and some delay |
| **Rising costs** | Limits, and turning off unused services | Needs monitoring |

**Security is shared.** A good provider may protect its servers better than a small company could. The customer must still manage passwords and permissions.

### Compute servers

A **compute server** provides processing power to run applications for remote users.

**Example:** staff at a medical imaging company have slow desktops. Instead of replacing them all every few years, the company sends large jobs to a compute server.

| Benefit | Limitation |
| --- | --- |
| Many processors are available when needed | Data must travel over the network |
| Staff can keep cheaper desktops | Everyone depends on the server and connection |
| Powerful hardware is shared, so it is idle less often | Users may have to wait at busy times |

**Move the work to the data.** If images are stored and processed in the same cloud, only the results need to be sent. This saves bandwidth and time.

**Five processors are not always five times faster.** Part of the work may have to run in order. See [Amdahl's Law](../week_1_discovering_computer_architecture/content.md#amdahls-law).

### Computing clusters

A **computing cluster** is a group of connected computers that work together. **High-performance computing (HPC)** uses clusters for very large problems, such as research simulations.

Users normally submit jobs to a **queue**, and a scheduler decides when each one runs.

| Group | Main benefits | Main concerns |
| --- | --- | --- |
| **Organisation** | Shared by many projects, full control of data | High cost, and hardware becomes outdated |
| **IT staff** | One system to manage and secure | Specialist skills, fair sharing, repairs |
| **Users** | Far more power than a desktop | Queues, learning the system, usage limits |

## Virtualisation

**Virtualisation** lets one physical computer run several **virtual machines (VMs)**. Each VM behaves like a separate computer with its own operating system.

A **hypervisor** is the software that creates the VMs and shares the hardware between them.

| Benefit | Limitation |
| --- | --- |
| **Better use of hardware:** several quiet systems share one server | If the server fails, all its VMs stop |
| **Isolation:** a crash in one VM should not affect others | A security fault in the hypervisor could affect all of them |
| **Flexible:** VMs can be created or moved quickly | Each VM needs its own memory and storage |
| **Different systems:** Linux and Windows on one computer | The hypervisor adds some overhead |

**How it supports the cloud:** a provider can put many customers on one server. Each has a private system, without needing a physical machine.

**Main limit:** too many VMs compete for CPU, memory and disk, so all become slower. See [Equations](equations.md#how-many-virtual-machines-fit).

### Native and hosted virtualisation

```text
Native                          Hosted

[ VM 1 ] [ VM 2 ]               [ VM 1 ] [ VM 2 ]
[   Hypervisor  ]               [   Hypervisor  ]
[    Hardware   ]               [ Operating system ]
                                [    Hardware   ]
```

| | Native | Hosted |
| --- | --- | --- |
| Hypervisor runs on | The hardware directly | A normal operating system, like an application |
| Performance | Better, with fewer layers | Lower |
| Ease of set-up | Harder | Easy |
| Also called | Bare-metal or type 1 | Type 2 |
| Best for | Servers and cloud providers | Testing and desktop use |

**Textbook difference:** it says native VMs are copies of the same base system, and hosted VMs can be any system. In practice, most native hypervisors can also run different operating systems.

### Local virtualisation

**Local virtualisation** runs a VM on the user's **own device** instead of a remote server. It often uses a hosted hypervisor.

**Example:** a Mac user runs Windows in a window to test a program. There is no need for a second computer or to restart into another system.

### Using a remote virtual machine

| Method | What the user sees | Best for |
| --- | --- | --- |
| **SSH** | A command line | Long jobs, managing servers, slow connections |
| **Remote desktop**, such as X11 | A full desktop | Graphical programs. Needs a fast connection |

**Virtualisation vs multi-user time-sharing:** time-sharing lets several users share **one** operating system. Virtualisation gives each user a **separate** one.

## Types of network

| Type | Covers | Example |
| --- | --- | --- |
| **LAN** (local area network) | A room, building or campus | Office Ethernet |
| **WAN** (wide area network) | A large area | Links between cities |
| **An internet** | Several networks joined by routers | A company's connected sites |
| **The Internet** | The global network | The public Internet |

**Connecting to the internet:** homes usually share a provider's cable with other customers. A bank or university may pay for a **dedicated line**. This gives guaranteed bandwidth and lower delay, but costs more.
