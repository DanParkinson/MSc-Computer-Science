# 7. File Systems

## How files are stored

- A **file system** records which sectors belong to each file.
- **FAT:** a table of every sector. If it is damaged, files cannot be found.
- **Boot sector:** holds the first code needed to load the OS.
- **Partition:** part of one drive. **Volume:** formatted storage, which can span drives.
- **Sector size:** small sectors waste less space, but there are more to track.
- Each file wastes about **half a sector** on average.

**Detail:** [File systems](../week_5_memory_management_and_file_systems/content.md#file-systems) · [Calculations](../week_5_memory_management_and_file_systems/equations.md#sectors-needed-by-a-file)

## Types of file system

- **FAT32:** works almost everywhere, but files are limited to 4 GB.
- **NTFS** (Windows), **APFS** (Apple) and **ext4** (Linux): more features, less compatible.

**Detail:** [Types of file system](../week_5_memory_management_and_file_systems/content.md#types-of-file-system)

## Access

- **Permissions** control who can read, change or run a file. Groups make them easier to manage.
- **Hidden is not secure.** It only prevents mistakes.
- **Symbolic link:** makes a file appear in another place.
- **Virtual root:** hides everything above a user's own directory.

**Detail:** [File attributes and permissions](../week_5_memory_management_and_file_systems/content.md#file-attributes-and-permissions)

## Compression

- **Lossless** restores the exact file. **Lossy** is smaller, but loses detail.
- **Run-length encoding:** stores a count and a value. Works only when values repeat in a row.
- **Huffman:** short codes for common values, long codes for rare ones.
- **Automatic compression** can speed up a slow disk, because less is read. It may slow down a fast one.

**Detail:** [File compression](../week_5_memory_management_and_file_systems/content.md#file-compression)

## Encryption, formats and resilience

- **Encryption** protects a stolen drive. If the key is lost, so is the data.
- **Compress before encrypting.** Encrypted data does not compress well.
- **Binary** files are small and fast. **XML** is larger, but easy to read and change.
- **Safe update:** write and check the new copy before deleting the old one.

**Detail:** [Encryption](../week_5_memory_management_and_file_systems/content.md#file-encryption) · [Formats](../week_5_memory_management_and_file_systems/content.md#file-formats) · [Resilience](../week_5_memory_management_and_file_systems/content.md#file-system-resilience)
