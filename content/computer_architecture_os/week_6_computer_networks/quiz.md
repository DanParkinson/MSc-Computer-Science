# Week 6 - Quiz Questions

Questions set by the module, with the correct answers only.

## Networking Fundamentals (6.2.4)

### Where in the OSI model would you find each of these?

- **A chat app:** application layer.
- **A circuit that converts groups of 8 bits into 8 bits plus a synchronising signal:** physical layer.
- **A Frame Check Sequence, such as a CRC, that detects errors in Ethernet frames:** data link layer.

### Why does the OSI model make it easier for applications to use a network?

- It gives an abstract view of the network, so programmers need little knowledge of how it works underneath.
- Lower layers handle reliable delivery and errors, so applications need to do little error checking.
- The lowest layers represent the hardware, so the layers above work in the same way on any type of network.

### What is a computer network?

A group of computers and devices connected to share resources and data.

### How do switches improve on bridges in managing traffic?

Switches use MAC addresses to forward data only to the segment that contains the intended recipient.

Bridges also filter traffic. The main difference is that a switch does this between many segments.

## Client-Server Knowledge Check (6.3.4)

### How do the custom heating system (Figure 13.6) and the web-based one (Figure 13.7) differ?

- The custom system needs special software on both the client and the server. The web-based system needs only a browser on the client.
- The custom client would probably need updating whenever the server changes. The web-based client would not.
- The web-based system works on almost any device that can show web pages, such as a smartphone.

### Which programming languages are relevant, and where are they used?

JavaScript runs in web pages on the client. Perl can handle HTTP requests on the server. The simplest version uses commands in a command shell, although this is not strictly a programming language.

## Core Networking Concepts (6.3.5)

### What is the main purpose of network node identification?

To uniquely identify each device within a network.

### What is the role of the sockets interface?

It enables software applications to send and receive data over a network.

### What does a distributed system aim to achieve?

Better scalability and reliability, by distributing tasks.

### What does the client do in a web-based client-server system?

It initiates requests for services or data.

## Cloud Infrastructure and Virtualisation (6.4.4)

### What is a significant benefit of cloud computing compared with in-house infrastructure?

Greater scalability and flexibility.

### What is native virtualisation?

Virtualisation that runs directly on the hardware.

### What role do virtual machines play in cloud computing?

They allow a single physical machine to run multiple isolated systems.

### What does the hypervisor run on in hosted virtualisation?

A traditional operating system.

## Week 6 Review (6.6)

### What is the main purpose of the OSI reference model?

To define a layered framework for network communication standards.

### How does TCP/IP differ from the OSI model?

TCP/IP is a practical implementation, while OSI is a theoretical framework.

### What does a network bridge do?

It connects two or more network segments to reduce traffic.

### What is the main function of routing?

To determine the best path for data to travel between networks.

### Web hosting, file sharing, DNS resolution and CPU overclocking: which is not a network service?

CPU overclocking.

### Which OSI layer is the sockets interface most closely related to?

The transport layer. Sockets give programs access to transport services, such as TCP, through port numbers. The interface sits between the application and transport layers.

### What makes distributed systems more fault-tolerant than centralised ones?

Redundancy and parallelism.

### What is a key challenge of in-house infrastructure?

High purchase costs and hardware maintenance.

### What is the main difference between local and hosted virtualisation?

Local virtualisation runs directly on the user's device.

### What is a compute server in cloud infrastructure?

A server that provides processing power to run applications and services.
