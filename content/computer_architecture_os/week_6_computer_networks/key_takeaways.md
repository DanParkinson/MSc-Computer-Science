# Week 6 - Key Takeaways

The short version for quick revision. Follow the links for detail.

## Lesson 1: Network Basics

### Module takeaways

- **OSI model:** seven layers, from physical signals up to applications. Each layer hides its details from the one above. [More](content.md#osi-reference-model)
- **TCP/IP model:** the four-layer version used by the internet. It combines some OSI layers. [More](content.md#tcpip-model)
- **Network security:** encryption can be used at several layers. End-to-end protects the whole journey, while link encryption protects one connection. [More](content.md#network-security)
- **Network structure:** nodes on one shared network compete for bandwidth, so performance falls as it grows. [More](content.md#network-performance)
- **Bridging and switching:** both split a network into segments and keep local traffic local. A switch handles many segments. [More](content.md#network-devices)
- **Client-server model:** a client sends a request, and a server uses its resources to send a response. [More](content.md#client-server-model)

### Also know

- **Bridge limit:** traffic that crosses uses both segments. If all traffic crosses, there is no gain. [More](equations.md#capacity-with-a-bridge)
- **Hub vs switch:** a hub sends data to everyone. A switch sends it only where needed. [More](content.md#network-devices)
- **Routing:** static is fast and simple. Dynamic can avoid failed or busy links, but uses some bandwidth. [More](content.md#static-vs-dynamic-routing)
- **Encapsulation:** data goes inside a packet, which goes inside a frame. Routers replace the frame header, but the final address stays the same. [More](content.md#encapsulation)
- **TCP vs UDP:** TCP sends lost data again. UDP does not, so it has less delay. [More](content.md#ip-tcp-and-udp)
- **Clients and servers are processes**, not machines. [More](content.md#client-server-model)

## Lesson 2: Getting Connected

### Module takeaways

- **Node identification:** every device needs a unique address. A MAC address is set by the manufacturer, while an IP address is given by the network. [More](content.md#network-addresses)
- **Services and sockets:** the sockets interface lets programs send and receive data without handling network details. [More](content.md#ports-and-sockets)
- **Distributed systems:** work is shared between computers, which can improve scalability and reliability. [More](content.md#distributed-systems)
- **Web-based client-server:** any browser can be the client, and updates are made only on the server. [More](content.md#custom-client-vs-web-based-client)
- **IP addressing:** the address lets data reach the correct computer across networks. [More](content.md#mac-and-ip-addresses)
- **Domain names:** DNS converts easy names into IP addresses. [More](content.md#domain-names-and-dns)

### Also know

- **IP address and port:** the address finds the computer, and the port finds the process. [More](content.md#ports-and-sockets)
- **Well-known ports:** 0-1023 are reserved. Web is 80 and email is 25. [More](content.md#ports-and-sockets)
- **IPv4 limit:** 32 bits give about 4.3 billion addresses, which is not enough. IPv6 has 128 bits. [More](content.md#ipv4-and-ipv6)
- **Private addresses:** can be reused in different local networks, which saves public ones. [More](content.md#private-addresses-and-dhcp)
- **DNS flexibility:** a site can move, or use several servers, while keeping the same name. [More](content.md#domain-names-and-dns)
- **Distributed is not always reliable:** one shared database can still stop everything. [More](content.md#distributed-systems)
- **Calculations:** number of addresses, hex conversion and servers needed. [More](equations.md#number-of-addresses)

## Lesson 3: Going Virtual

### Module takeaways

- **Cloud computing:** rents remote resources, which can grow or shrink with demand. [More](content.md#cloud-computing)
- **In-house infrastructure:** gives full control, but needs money at the start, skilled staff and backups. [More](content.md#cloud-vs-in-house)
- **Compute servers and VMs:** a compute server provides remote processing power. Virtual machines let many users share it. [More](content.md#compute-servers)
- **Virtualisation types:** native runs on the hardware, hosted runs on an operating system, and local runs on the user's own device. [More](content.md#native-and-hosted-virtualisation)
- **Cost and efficiency:** sharing hardware reduces idle time, and paying for use avoids a large purchase. [More](content.md#virtualisation)
- **Modern IT:** cloud suits changing demand and staff in many places. [More](content.md#cloud-vs-in-house)

### Also know

- **Hypervisor:** the software that creates virtual machines and shares the hardware between them. [More](content.md#virtualisation)
- **Cloud is not always cheaper:** owning can cost less for steady use over several years. [More](equations.md#cloud-break-even-point)
- **Cloud risks:** internet failure, vendor lock-in, privacy and rising costs. [More](content.md#risks-of-using-the-cloud)
- **Move the work to the data:** process large files where they are stored, and send only the results. [More](content.md#compute-servers)
- **Shared risk:** if a physical server fails, all its virtual machines stop. [More](content.md#virtualisation)
- **SSH vs remote desktop:** SSH gives a command line and needs little bandwidth. A desktop needs a fast connection. [More](content.md#using-a-remote-virtual-machine)
