# Computer Networking - Coding Question

Section 4 of the assessment: 1 programming question, any language, 5 marks.
Subject `tactical`, topic `network-protocols-and-services`, subtopic `subnetting-and-cidr`.

## Networking - Subnet Boundary Check (medium / apply)

The network team at a college campus is re-carving its address space, and every request that reaches the help desk is the same one: an engineer has a device address and a prefix length, and needs to know which block that device actually sits in before deciding whether two machines can talk directly.

Write a program that reads an IPv4 address in dotted-decimal notation and a prefix length, then reports the network address of the block, its broadcast address, and how many addresses in the block are usable by hosts.

The prefix length says how many leading bits are fixed for the network. The network address keeps those bits and sets the rest to 0; the broadcast address keeps them and sets the rest to 1. Of the addresses between them, the network address and the broadcast address are reserved, so the usable host count is two fewer than the size of the block.

### Input Format
- Line 1: an IPv4 address in dotted-decimal form, such as `192.168.10.70`
- Line 2: an integer prefix length between 8 and 30

### Output Format
- Three lines: the network address, the broadcast address, and the number of usable host addresses.

### Constraints
- The address is always four numbers between 0 and 255 separated by dots.
- The prefix length is always an integer from 8 to 30 inclusive.
- Print the three values on separate lines, with no extra text.

### Testcases

| # | Input | Expected output |
| - | ----- | --------------- |
| 1 | `192.168.10.70 / 26` | `192.168.10.64 / 192.168.10.127 / 62` |
| 2 | `10.0.0.1 / 8` | `10.0.0.0 / 10.255.255.255 / 16777214` |
| 3 | `172.16.45.200 / 20` | `172.16.32.0 / 172.16.47.255 / 4094` |
| 4 | `192.168.1.130 / 25` | `192.168.1.128 / 192.168.1.255 / 126` |
| 5 | `203.0.113.77 / 30` | `203.0.113.76 / 203.0.113.79 / 2` |
| 6 | `8.8.8.8 / 24` | `8.8.8.0 / 8.8.8.255 / 254` |
| 7 | `192.168.0.255 / 16` | `192.168.0.0 / 192.168.255.255 / 65534` |

### Starter code shown to students

**python**

```python
# Read the input, work out the answer, and print it.

# ----- start your solution -----


# ----- end your solution -----
```

**c**

```c
#include <stdio.h>

int main(void) {
    /* ----- start your solution ----- */


    /* ----- end your solution ----- */
    return 0;
}
```

**cpp**

```cpp
#include <iostream>
using namespace std;

int main() {
    // ----- start your solution -----


    // ----- end your solution -----
    return 0;
}
```

**java**

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        // ----- start your solution -----


        // ----- end your solution -----
    }
}
```

**javascript**

```javascript
const input = require('fs').readFileSync(0, 'utf-8').split('\n');

// ----- start your solution -----


// ----- end your solution -----
```

**sh**

```bash
#!/bin/sh

# ----- start your solution -----


# ----- end your solution -----
```


### Reference solutions

**python** - verified on all 7 testcases

```python
ip = input().strip()
prefix = int(input().strip())

octets = [int(part) for part in ip.split(".")]
address = (octets[0] << 24) | (octets[1] << 16) | (octets[2] << 8) | octets[3]

size = 2 ** (32 - prefix)          # addresses in the block
network = address // size * size
broadcast = network + size - 1


def dotted(value):
    return ".".join(str((value >> shift) & 0xFF) for shift in (24, 16, 8, 0))


print(dotted(network))
print(dotted(broadcast))
print(size - 2)
```

**c** - verified on all 7 testcases

```c
#include <stdio.h>

int main(void) {
    unsigned long a, b, c, d, prefix;
    if (scanf("%lu.%lu.%lu.%lu", &a, &b, &c, &d) != 4) return 1;
    if (scanf("%lu", &prefix) != 1) return 1;

    unsigned long address = (a << 24) | (b << 16) | (c << 8) | d;
    unsigned long size = 1UL << (32 - prefix);   /* addresses in the block */
    unsigned long network = address / size * size;
    unsigned long broadcast = network + size - 1;

    printf("%lu.%lu.%lu.%lu\n", network >> 24 & 255, network >> 16 & 255,
           network >> 8 & 255, network & 255);
    printf("%lu.%lu.%lu.%lu\n", broadcast >> 24 & 255, broadcast >> 16 & 255,
           broadcast >> 8 & 255, broadcast & 255);
    printf("%lu\n", size - 2);
    return 0;
}
```

**cpp** - verified on all 7 testcases

```cpp
#include <iostream>
using namespace std;

int main() {
    unsigned long a, b, c, d, prefix;
    char dot;
    cin >> a >> dot >> b >> dot >> c >> dot >> d >> prefix;

    unsigned long address = (a << 24) | (b << 16) | (c << 8) | d;
    unsigned long size = 1UL << (32 - prefix);   // addresses in the block
    unsigned long network = address / size * size;
    unsigned long broadcast = network + size - 1;

    cout << (network >> 24 & 255) << "." << (network >> 16 & 255) << "."
         << (network >> 8 & 255) << "." << (network & 255) << "\n";
    cout << (broadcast >> 24 & 255) << "." << (broadcast >> 16 & 255) << "."
         << (broadcast >> 8 & 255) << "." << (broadcast & 255) << "\n";
    cout << size - 2 << "\n";
    return 0;
}
```

**java** - NOT VERIFIED - javac is unavailable on this machine

```java
import java.util.*;

class Main {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        String[] octets = scanner.next().trim().split("\\.");
        long prefix = scanner.nextLong();

        long address = 0;
        for (String octet : octets) {
            address = address * 256 + Long.parseLong(octet);
        }
        long size = 1L << (32 - prefix);          // addresses in the block
        long network = address / size * size;
        long broadcast = network + size - 1;

        System.out.println(dotted(network));
        System.out.println(dotted(broadcast));
        System.out.println(size - 2);
    }

    static String dotted(long value) {
        return (value >> 24 & 255) + "." + (value >> 16 & 255) + "."
             + (value >> 8 & 255) + "." + (value & 255);
    }
}
```

**javascript** - verified on all 7 testcases

```javascript
const lines = require('fs').readFileSync(0, 'utf-8').split('\n');
const octets = lines[0].trim().split('.').map(Number);
const prefix = Number(lines[1].trim());

const address = octets[0] * 16777216 + octets[1] * 65536
              + octets[2] * 256 + octets[3];
const size = Math.pow(2, 32 - prefix);          // addresses in the block
const network = Math.floor(address / size) * size;
const broadcast = network + size - 1;

const dotted = (value) => [16777216, 65536, 256, 1]
  .map((unit) => Math.floor(value / unit) % 256).join('.');

console.log(dotted(network));
console.log(dotted(broadcast));
console.log(size - 2);
```

**sh** - verified on all 7 testcases

```bash
#!/bin/sh
read ip
read prefix

old_ifs=$IFS
IFS=.
set -- $ip
IFS=$old_ifs

address=$(( ($1 << 24) | ($2 << 16) | ($3 << 8) | $4 ))
size=$(( 1 << (32 - prefix) ))          # addresses in the block
network=$(( address / size * size ))
broadcast=$(( network + size - 1 ))

printf '%d.%d.%d.%d\n' $((network >> 24 & 255)) $((network >> 16 & 255)) \
                       $((network >> 8 & 255)) $((network & 255))
printf '%d.%d.%d.%d\n' $((broadcast >> 24 & 255)) $((broadcast >> 16 & 255)) \
                       $((broadcast >> 8 & 255)) $((broadcast & 255))
printf '%d\n' $((size - 2))
```
