# 9. Security

## Layered security

| Defence | Stops | Misses |
| --- | --- | --- |
| **Virus checker** | Known viruses | New and polymorphic viruses |
| **Firewall** | Unwanted network traffic | Attacks in allowed traffic, USB drives |
| **Encryption** | Others reading data | Theft while unlocked, deletion |
| **Validation** | Changed or fake data being trusted | Data being read |
| **Memory protection** | One process reading another's memory | Side-channel and DMA attacks |

- **Use several**, because each one misses something.
- **Main trade-off:** more security usually costs speed, money or convenience.
- **The OS** isolates processes and limits rights, but relies on correct hardware and careful users.

**Detail:** [Layered security](../week_7_security_and_resilience/content.md#layered-security)

## Threats

- **A virus must run to do damage.** It spreads through tricked users, software flaws, networks and USB drives.
- **Steals data:** logs keys, copies files, uses the camera or microphone.
- **Interferes with data:** corrupts, deletes or encrypts files (**ransomware**).
- **Virus:** needs another program. **Worm:** runs and spreads by itself.
- **Denial of service:** overloads a server. Blocking addresses helps, but attackers can switch.

**Detail:** [Viruses](../week_7_security_and_resilience/content.md#viruses)

## Architectural exploits

- They use **hardware behaviour** to see data that the OS should protect.
- **Spectre:** speculative work is undone, but traces stay in the cache. Timing reveals them.
- **TLBleed:** uses timing in the TLB. **DMA attack:** a plugged-in device reads memory directly.
- **Hard to stop:** no clear signature, little trace, and hardware cannot easily be changed.
- **Fixes cost speed**, such as turning off Hyperthreading. This matters most on shared cloud servers.

**Detail:** [Architectural exploits](../week_7_security_and_resilience/content.md#architectural-exploits)

## Encryption and validation

- **Encryption** (AES, RSA) keeps data private. **Hashing** (SHA) shows if data has changed.
- **SHA is not encryption.** The original data cannot be recovered.
- A hash alone does not prove **who** sent the data. A digital signature does.
- No method is unbreakable. The aim is to make breaking it not worth the effort.

**Detail:** [Encryption and validation](../week_7_security_and_resilience/content.md#encryption-and-validation)

## Buffer overflow

- C does not check array bounds. Extra data can overwrite the **return address** on the stack.
- An attacker may then control where the program goes next.
- **Small overflows may cause no crash**, so the bug stays hidden.
- **Fix the cause:** check lengths, and use `fgets` instead of `gets`.
- **Limit the damage:** canaries detect a changed stack, and ASLR makes addresses hard to guess.
- **gdb:** pause before and after the write, and compare the stack to find the cause.

**Detail:** [Buffer overflow](../week_7_security_and_resilience/content.md#buffer-overflow) · [gdb](../week_7_security_and_resilience/content.md#debugging-with-gdb)
