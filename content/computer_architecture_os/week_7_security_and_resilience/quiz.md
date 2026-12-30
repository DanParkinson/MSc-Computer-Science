# Week 7 - Quiz Questions

Questions set by the module, with the correct answers only.

## The Virus Check (7.2.2)

### In what three ways could a virus steal data?

- Log the keys that are pressed.
- Copy local files to a remote server.
- Intercept the camera or microphone.

### In what three ways may a virus interfere with data?

- Corrupt files.
- Delete files.
- Encrypt files.

### What is an architectural exploit?

A way for a virus to see data that the operating system's protection should make inaccessible. It does this by using the processor's complex architecture in an unexpected way.

Normally, the OS does not let one process see another's data. See [architectural exploits](content.md#architectural-exploits).

## Fundamentals of System Resilience (7.3.2)

### What is the purpose of redundancy, and what is one disadvantage?

Several components provide the same capability. If one fails, the others continue, so the system keeps working at the same level.

It needs more components, so it is more expensive. It may also use more space and power.

### Give an example where redundancy keeps a system as safe as possible.

An automated vehicle control system. Several processors perform the same task and must agree on their calculations, so that a fault does not cause the wrong behaviour.

### A keyboard, monitor and mouse each have a 0.5% failure rate in a given period. What is the probability of no failures?

$0.995 \times 0.995 \times 0.995 = 0.985 =$ **98.5%**

### What is the probability that both the keyboard and mouse fail in the same period?

$0.005 \times 0.005 = 0.000025 =$ **0.0025%**

## Week 7 Review (7.6)

### What is a security threat?

Any potential danger that can exploit a vulnerability to compromise system integrity.

### HTTPS, kernel panic, SQL injection and Trojan horse: which is an example of a computer virus?

Trojan horse.

Strictly, a Trojan horse is malware that pretends to be a useful program. Unlike a virus, it does not copy itself. It is still the best answer here.

### What makes architectural exploits particularly dangerous?

They exploit flaws in a system's physical design or low-level logic.

### What is the primary function of a firewall?

Filtering and regulating network traffic based on security rules.

### What is encryption?

A process that converts data into a secure, unreadable format.

### How does redundancy improve data resilience?

It allows systems to recover or continue working even after a component fails.

### Why are redundant systems used in safety-critical applications, such as aviation and healthcare?

To ensure continued operation if a component fails.

### What is one disadvantage of redundancy?

Higher cost and use of resources.

### What best shows the relationship between resilience and safety?

A system that can recover from failure without endangering users or data.

### What does a system designed for graceful degradation do?

It operates more slowly or with limited features after a failure.
