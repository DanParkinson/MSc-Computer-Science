# Week 6 - Example Answers

Practice questions based on the module's topics unless marked otherwise. For how to pick up marks, see [Practice exam](../practice_exam.md#how-to-pick-up-marks).

## Contents

- [Improving a busy office network (exam style)](#improving-a-busy-office-network-exam-style)
- [OSI vs TCP/IP](#osi-vs-tcpip)
- [Bridging, switching and routing](#bridging-switching-and-routing)
- [The client-server model](#the-client-server-model)
- [How networks deliver data reliably](#how-networks-deliver-data-reliably)
- [Security at different network layers](#security-at-different-network-layers)
- [Scaling a web shop (exam style)](#scaling-a-web-shop-exam-style)
- [IP addresses and domain names](#ip-addresses-and-domain-names)
- [How addressing helps to design and troubleshoot applications](#how-addressing-helps-to-design-and-troubleshoot-applications)
- [The shortage of IPv4 addresses](#the-shortage-of-ipv4-addresses)
- [Moving a medical imaging company to the cloud (exam style)](#moving-a-medical-imaging-company-to-the-cloud-exam-style)
- [How virtualisation improves efficiency](#how-virtualisation-improves-efficiency)
- [Native vs hosted virtualisation](#native-vs-hosted-virtualisation)
- [A university computing cluster from different viewpoints](#a-university-computing-cluster-from-different-viewpoints)

## Improving a busy office network (exam style)

An office has one shared 100 Mbit/s network. Nodes A and B exchange 60 Mbit/s, C and D exchange 50 Mbit/s, and A and C exchange 10 Mbit/s.

**(a) Calculate the total load and explain the problem.**

- Total = 60 + 50 + 10 = **120 Mbit/s**
- Capacity = 100 Mbit/s

The network needs 20% more bandwidth than it has. Nodes must wait longer to send, and collisions become more common. Each collision wastes bandwidth, because the data must be sent again. Even 100 Mbit/s of useful data would not be possible, since packet headers also use some of it.

**(b) A bridge separates A and B from C and D. Calculate the load on each segment and the total capacity.**

- Segment 1 (A and B) = 60 + 10 = **70 Mbit/s**, or 70% of its bandwidth
- Segment 2 (C and D) = 50 + 10 = **60 Mbit/s**, or 60%
- Total capacity = (2 × 100) - 10 = **190 Mbit/s**

The 10 Mbit/s flow uses both segments, but counts only once in the total.

**(c) Critically analyse why the bridge improves performance, and when it would not.**

The bridge filters traffic. Data between A and B stays in segment 1, so C and D can communicate at the same time. Both segments now have spare bandwidth, which reduces waiting and collisions.

The gain depends on where the traffic goes. Here, only 10 of the 120 Mbit/s crosses the bridge. If A mainly communicated with C, most data would use both segments. With 100 Mbit/s crossing, the total capacity would be only 100 Mbit/s, the same as before. The bridge also does not make one connection faster: A and B are still limited to 100 Mbit/s. The network should therefore be divided by looking at who communicates, not just where people sit.

**(d) Critically evaluate a switch and a faster network as alternatives.**

A switch could give each node its own segment. This would remove most competition and allow new staff to be added easily. It costs more than a simple bridge, and if it fails, every node may lose its connection. A spare switch reduces this risk.

A 1 Gbit/s network would provide ten times the bandwidth, including for a single connection. However, it may need new cables and adapters. If it is still shared, collisions can also return as traffic grows.

I would choose a switch, because it solves the sharing problem and allows for growth without rewiring the building. A faster network would be justified later if single connections need more than 100 Mbit/s.

**Key points:** load compared with capacity, crossing traffic counted once, filtering, dependence on traffic pattern, single connection limit, cost and failure, justified choice.

## OSI vs TCP/IP

OSI and TCP/IP both divide networking into layers. Each layer does one job and hides its details from the layer above. They differ in purpose and in how finely they divide the work.

OSI has seven layers and is mainly a reference model. It separates jobs clearly, from physical signals up to the application. This helps people to describe networks and find faults. If a cable is broken, for example, the problem is in the physical layer.

TCP/IP has four layers and describes the system used by the internet. It combines OSI's application, presentation and session layers into one, and its data link and physical layers into another. This is more practical, because many programs do not need the top three separated.

The difference is a trade-off. OSI is more precise, but building all seven layers separately could add processing and repeat work. TCP/IP is simpler and widely supported, but one layer may cover several different jobs.

In practice, they are used together. A programmer uses TCP/IP to build a chat application, without needing to know whether the user is on WiFi or cable. An engineer may use OSI terms to work out why it has failed. TCP/IP is better for building networks, while OSI is better for explaining and analysing them.

**Key points:** shared idea of abstraction, seven vs four layers, which layers combine, theory vs practice, example of each in use, judgement.

## Bridging, switching and routing

Bridges, switches and routers all direct data so that it goes only where it is needed. They work at different scales.

A bridge divides a local network into two segments. It blocks data that does not need to cross, so both segments can work at the same time. This is cheap and effective when each group mostly communicates within itself. It helps little when most data crosses the bridge.

A switch does the same for many segments. It uses a table of addresses to choose the correct port, so several transfers can take place at once. Extra links between switches can also provide another path if one fails. It costs more and is more complex to manage.

A router connects different networks, such as an office and the internet. Static routes are fast and predictable but cannot avoid a failed link. Dynamic routes adapt to faults and heavy traffic, but use some bandwidth to share information.

They also support security. A hub sends all data to every node, while bridges and switches limit how far it spreads. This makes it harder to read other people's data, but it is not enough by itself. Private data should still be encrypted.

A modern network needs a combination: switches inside buildings for efficient local traffic, and routers between networks to choose the best path.

**Key points:** role of each device, filtering, traffic pattern, static vs dynamic routing, security benefit and its limit, combined design.

## The client-server model

In the client-server model, a client requests a service and a server provides it. When a user opens a web page, the browser sends a request. The web server finds the file and sends a response, and the browser displays it. Email works in a similar way, with the server storing messages until a client asks for them.

Clients and servers are processes rather than machines. One computer can therefore run a web server and an email server together, and the client may be on the same computer or in another country.

The model explains several strengths of online services. Data is kept in one place, so every user sees the same version. Updates and security can be managed centrally. Clients can also be simple devices, because the server does much of the work.

It also explains their weaknesses. If the server fails, every client loses the service. If too many clients connect, responses become slow. The network adds delay, and the server is a valuable target for attackers. Using several servers reduces the first two problems, but costs more and means that data must be kept consistent between them.

The model suits services where many users need shared, controlled data, such as a bank. It is less suitable for work that must continue without a connection, where some processing should stay on the client.

**Key points:** request and response steps, processes not machines, web and email examples, central control, failure and overload, mitigation and cost, judgement.

## How networks deliver data reliably

A program does not send data directly to another program. Several components work together, each solving part of the problem.

First, the program makes a system call to pass its data to the operating system. The protocol software puts the data into a packet with the address of the final host. It then places the packet inside a frame addressed to the next device. The network adapter sends the frame over the cable or wireless link.

A router receives the frame, reads the packet's destination and looks up the next step in its routing table. It replaces the frame header with one for the next network. This lets data cross networks that use different technology. The final host removes the headers and gives the data to the correct program.

Errors can occur at any stage. A CRC detects damaged frames. TCP notices missing data and sends it again. Dynamic routing can find another path if a link fails. Bridges and switches improve efficiency by keeping local traffic away from other segments.

Reliability has a cost. Headers and checks use bandwidth, and sending data again causes delay. This is worthwhile for a file, where every byte must be correct. A live call may prefer UDP, because a repeated sound would arrive too late to be useful. The best design therefore depends on whether accuracy or low delay matters more.

**Key points:** system call, packet inside a frame, router changes the frame header, error detection vs sending again, efficiency, overhead, TCP vs UDP judgement.

## Security at different network layers

Data may pass through many devices before it reaches its destination. Encryption can protect it at more than one layer, and each choice covers a different part of the journey.

End-to-end encryption works at the application layer. The sender encrypts the data and only the receiver can decrypt it. A messaging app can use this so that routers, and even the service provider, cannot read the content. However, the devices that deliver the data still need its address, so an observer may learn who is communicating.

Encryption at the data link layer protects one link, such as the WiFi connection between a laptop and a router. It covers everything sent over that link, including programs that do not encrypt their own data. The weakness is that protection ends at the router, and the data may continue without it.

Using both gives better protection. If one layer fails or is set up badly, the other still helps. The cost is extra processing and more keys to manage. Encryption also cannot help if a device at either end has been infected.

End-to-end encryption should be the priority for private data, because it protects the whole journey. Link encryption is still necessary for wireless networks, where anyone nearby can receive the signal.

**Key points:** where each works, what each protects and misses, examples, layered defence, overhead, limits of encryption, judgement.

## Scaling a web shop (exam style)

An online shop runs on one server that handles 250 requests per second. At peak times it receives 900. Its web pages and database are both on this server.

**(a) Calculate how many servers are needed, with and without cover for one failure.**

- 900 / 250 = 3.6, rounded up to **4 servers**
- If one of these fails: 3 × 250 = 750 requests per second, which is too few
- With one spare: **5 servers**. If one fails, 4 × 250 = 1000, which is enough

**(b) Explain how a customer's request reaches the correct program on a server.**

The browser uses DNS to convert the shop's domain name into an IP address. DNS can hold several addresses for one name, so requests can be shared between servers. The IP address takes the data to one server. Port 80 then identifies the web server process. The customer's computer uses a temporary port, so the reply returns to the correct program. The two socket addresses together identify the connection.

**(c) Critically analyse how a distributed design affects reliability and scalability.**

With one server, any fault closes the whole shop. At peak times it is also overloaded, so customers wait or give up. Several servers solve both problems for web pages, because each request can go to any working server. More can be added before busy periods.

The database remains a weakness. If all five web servers use one database, its failure still stops every sale. It may also become the new bottleneck, since adding web servers sends it more requests. Copying the database helps, but the copies must agree. Otherwise, two customers could buy the last item. The benefit of distribution is therefore greatest for work that can be done independently, such as showing product pages.

**(d) Critically evaluate a web-based client against a custom app for this shop.**

A web-based client works on almost any device with a browser. Customers do not need to install anything, and price or design changes are made only on the server. A faulty update can also be reversed quickly. The drawbacks are that it needs a connection and leaves most of the work to the servers.

A custom app could do more on the customer's phone, which reduces server load. It could also keep some information available offline. However, it must be built for different devices, and customers may continue using old versions. The server would have to support these.

I would keep the web-based client as the main service, because reaching every customer matters most. An app could be added later for regular customers if the extra cost is justified.

**Key points:** rounding up, capacity after a failure, DNS, IP and port roles, shared database as a weak point, consistency, comparison linked to a shop, judgement.

## IP addresses and domain names

Computers and people need different types of address. An IP address is a number that routers can process quickly to find a path. A domain name is easier for people to remember. The Domain Name System (DNS) connects the two.

When a user enters a name, the browser asks a DNS server for the matching IP address. It then uses that number to connect. Once the address is known, the name is not needed to route the data.

This separation has further benefits. A company can move its website to a new server by updating DNS, and users keep the same name. One name can also have several addresses. Requests can then be shared between servers, and the site can continue if one fails.

There are weaknesses. The look-up adds a small delay, and changes to DNS may take time to reach everyone. If DNS fails, a working website seems to be offline. An attacker who changes the answer could also send users to a false site.

These risks can be reduced by storing recent answers, running several DNS servers and checking the identity of websites. The system is well worth its cost, because the internet would be much harder to use and change if everyone relied on numbers.

**Key points:** needs of people and machines, look-up steps, easy moves, several addresses, delay and failure, security, judgement.

## How addressing helps to design and troubleshoot applications

A networked application needs to find both the correct computer and the correct program on it. The IP address does the first job and the port number does the second. A programmer who understands this can design connections properly and find faults in a logical order.

In design, a server should use a known port, because clients must know where to connect. A client can use a temporary port chosen by the operating system. The programmer should use a domain name rather than a fixed IP address, since the server may move. They should also support IPv6, because there are not enough IPv4 addresses for every device.

When something fails, each part can be checked separately. If the name does not produce an address, the problem is DNS. If the address works but the port does not respond, the server program may have stopped or be blocked by a firewall. The `netstat` command shows which connections and ports are active. Testing with `localhost` shows whether the program works before the network is involved.

Private addresses are a common cause of confusion. A program may work inside an office but not from home, because an address such as 192.168.0.46 has meaning only on the local network.

The sockets interface hides most network details, which makes programs simpler. That helps until something fails. Understanding the layers below then saves time, because the programmer can test one part at a time instead of guessing.

**Key points:** IP vs port, server and client ports, names instead of fixed addresses, ordered fault finding, `netstat` and `localhost`, private addresses, abstraction and its limit.

## The shortage of IPv4 addresses

An IPv4 address has 32 bits, which gives about 4.3 billion values. There are already more connected devices than this, so not every device can have its own public address.

Private addresses are one solution. A home or company uses addresses such as 192.168.X.X internally and shares a small number of public ones. The same private addresses can be reused in millions of networks. This is cheap and works with existing equipment. It also means that outside computers cannot normally reach internal devices directly, which gives some protection. However, that makes some services harder to provide, such as connecting to a camera at home.

IPv6 solves the problem fully. Its 128-bit addresses allow about 3.4 × 10³⁸ values, so every device could have a unique one. The difficulty is moving to it. Networks, devices and software must support it, and many must run both versions for years.

DHCP also helps by giving addresses only to devices that are connected, so they can be reused. It reduces waste but does not create more addresses.

Private addressing has been a practical way to extend the life of IPv4, but it treats the symptom. IPv6 is the better long-term solution, because the number of devices continues to grow. New systems should support both during the change.

**Key points:** calculation of the limit, private addresses, DHCP, IPv6, cost of change, short-term vs long-term judgement.

## Moving a medical imaging company to the cloud (exam style)

A medical imaging company can buy a server for £12,000, with running costs of £300 a month, or rent cloud services for £800 a month. Staff work in several places, and storage needs are growing. Each image is 500 MB.

**(a) Calculate when buying becomes cheaper than renting.**

- Monthly difference = 800 - 300 = £500
- Break-even = 12,000 / 500 = **24 months**

**(b) Calculate the time to download one image at 100 Mbit/s.**

- 500 MB × 8 = 4000 Mbit
- 4000 / 100 = **40 seconds**

This ignores packet headers and other traffic, so the real time would be longer.

**(c) Critically analyse the problems of an in-house server for this company.**

The company must pay £12,000 before gaining any benefit, and must guess how much storage it will need. If it buys too little, it must upgrade early. If it buys too much, money is wasted on unused space. A single server is also a single point of failure. Medical images cannot simply be lost, so the company would need a second server, backups in another building and staff with the skills to manage them. These costs are missing from the £300 estimate, so the true break-even point would be later than 24 months.

Location is another problem. Staff in several places would all depend on the internet connection at one office. The main advantage is control, because the company decides exactly where private data is stored.

**(d) Critically evaluate cloud storage and cloud processing as a solution.**

Cloud storage fits the growing demand, because the company pays for what it uses. The provider supplies backups and spare machines, and staff can connect from anywhere. However, downloading and saving each image still takes 40 seconds each way.

Cloud processing addresses this. If images are stored and processed in the same cloud, only small results are sent. Several processors can also shorten long jobs. Staff can then keep cheaper computers.

There are risks. An internet failure would stop work, and moving large archives to another provider could be slow and expensive. Medical data also needs encryption, strict permissions and a suitable storage country. The provider protects its servers, but the company remains responsible for who has access.

I would recommend the cloud for both storage and processing. The company is small, its needs are growing and its staff are spread out. It should keep an independent backup and review costs yearly, because owning may become cheaper if demand becomes steady.

**Key points:** calculations with units, hidden in-house costs, growth and location, moving the work to the data, lock-in and privacy, recommendation linked to this company.

## How virtualisation improves efficiency

Virtualisation lets one physical computer run several virtual machines. Each has its own operating system, and a hypervisor shares the hardware between them.

The main gain is better use of resources. Many servers are busy for only part of the day. If ten lightly used systems run on one strong server, less hardware, space and power are needed. Because the systems are separate, a crash in one should not affect the others.

It also changes how organisations manage IT. A new virtual machine can be created in minutes instead of ordering hardware. It can be copied before an update and restored if something goes wrong. Cloud providers depend on this, because many customers can share one server while each appears to have a private machine.

There are limits. The hypervisor uses some CPU time and memory. If too many virtual machines are busy together, they compete and all slow down. The physical server also becomes a bigger risk, since its failure stops every system on it. It is easy to create machines and then forget to update them, which weakens security.

These problems can be managed by leaving spare capacity, running copies on more than one server and removing unused machines. Virtualisation is well suited to many small or changing workloads. A single program that needs all of a server's power may run better directly on the hardware.

**Key points:** sharing idle hardware, isolation, quick set-up, cloud use, overhead and competition, single point of failure, judgement by workload.

## Native vs hosted virtualisation

Both types use a hypervisor to run virtual machines. The difference is what the hypervisor runs on.

In native virtualisation, the hypervisor runs directly on the hardware. There is no full operating system underneath, so there are fewer layers and less overhead. This gives better performance and leaves fewer places for faults or attacks. The drawback is that it usually needs a dedicated machine and specialist skills.

In hosted virtualisation, the hypervisor runs as an application on a normal operating system. It is easy to install, and the user can keep using their other programs. A developer with a Mac can test software on Windows without buying another computer. However, requests pass through an extra operating system, which reduces performance. If that system crashes or restarts, every virtual machine stops.

The right choice depends on the purpose. A cloud provider needs to run many machines efficiently and reliably, so native virtualisation is better. A developer who occasionally needs another system would gain little from this extra performance. Hosted virtualisation is cheaper and more convenient for them.

**Key points:** where the hypervisor runs, overhead, dependence on the host system, ease of use, example of each, judgement by purpose.

## A university computing cluster from different viewpoints

A computing cluster joins many computers so that they can work on large problems. A university may provide one for research, but its value looks different to each group. This answer uses general points rather than facts about a particular cluster.

For the university, one shared system can support many projects. It avoids each department buying its own servers, and private research data stays under the university's control. The cost is high, however, and hardware becomes outdated within a few years. The investment is worthwhile only if the cluster is used heavily.

For IT staff, one central system is easier to secure and update than many separate ones. It also needs specialist skills. Staff must share time fairly between users, deal with failures and plan upgrades without stopping long jobs.

For students and researchers, the cluster provides far more power than a desktop. A task that would take weeks might finish in hours, if it can be divided. They may have to wait in a queue, learn to use the command line and change their programs to run in parallel.

These priorities can conflict. High use gives the university good value, but creates longer queues for users. Renting cloud capacity at busy times could help, although it adds cost and may not suit private data.

A shared cluster is a good choice where demand is steady and heavy. For occasional large jobs, the public cloud is likely to be better value.

**Key points:** different priorities, cost and utilisation, skills and fair sharing, queues and parallel work, conflict between groups, comparison with public cloud, judgement.
