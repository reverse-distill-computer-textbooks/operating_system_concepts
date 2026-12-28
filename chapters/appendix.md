# Appendix: Influential systems, BSD and Mach

Almost every idea in this course appeared first in a particular system, often on hardware that could barely afford it. Knowing where an idea came from tells you which problem it solved, and lets you recognise it when it returns. The book's appendices cover many early systems; these notes give each one its lasting contribution, then look at BSD and Mach.

## A.1 Feature migration

Features move from mainframes to smaller machines as hardware grows: multiprogramming, virtual memory and protection went from mainframes to minicomputers, PCs and phones.

## Early systems

Operators ran one job at a time; then **batch** systems sequenced jobs, **spooling** overlapped I/O and **multiprogramming** kept the CPU busy.

## Influential systems

| System | What it contributed |
| --- | --- |
| Atlas | demand paging and the first virtual memory with replacement |
| XDS-940 | early timesharing with paging |
| THE | layered design, semaphores |
| RC 4000 | a small **nucleus** with message passing: the microkernel idea |
| CTSS | interactive timesharing, multilevel feedback queues |
| MULTICS | segmentation with paging, rings, hierarchical files, a system in a high-level language |
| IBM OS/360 | one system across a machine family, and a lesson in the cost of size |
| TOPS-20 | a friendly command interface and virtual memory on the DEC-10 |
| CP/M and MS-DOS | personal computing without protection |
| Macintosh and Windows | graphical interfaces for everyone |
| Mach | a microkernel with tasks, threads, ports and external pagers |
| Hydra, CAP | capability-based protection |

```python
born_in = {"demand paging": "Atlas", "semaphores": "THE", "rings": "MULTICS", "message-passing nucleus": "RC 4000"}
assert born_in["semaphores"] == "THE"
```

## The BSD system

Berkeley's line of UNIX added demand paging, the **fast file system** (cylinder groups, larger blocks), **sockets** and TCP/IP, and job control. FreeBSD, NetBSD and OpenBSD continue it, and parts live in macOS. Its design follows UNIX: processes, a uniform file-descriptor interface and a monolithic kernel. Its scheduler favours interactive processes by lowering the priority of those that use the CPU.

```c
#include <assert.h>
#include <sys/socket.h>
#include <sys/stat.h>
#include <unistd.h>

int main(void) {
    int s = socket(AF_INET, SOCK_STREAM, 0);        /* a socket is a descriptor like any other */
    struct stat st;
    assert(s >= 0 && fstat(s, &st) == 0 && S_ISSOCK(st.st_mode));
    assert(close(s) == 0);
    return 0;
}
```

## The Mach system

Designed at Carnegie Mellon to be a small, extensible base for multiprocessors. Its concepts:

- **Task** (address space and rights) and **thread** (execution): the separation most systems now make.
- **Ports** and **messages:** all services are reached by sending to a port; holding the right to send is a capability.
- **Memory objects** managed by user-level **pagers**, with copy-on-write used to pass large messages cheaply.

The early versions kept BSD code in the kernel; the pure microkernel version paid heavily for message passing. Mach survives inside Apple's XNU, where the BSD layer and Mach share one address space: the performance lesson in one sentence.

```python
ports = {"log": []}

def send(rights, port, message):
    if port not in rights:
        raise PermissionError("no send right")
    ports[port].append(message)

send({"log"}, "log", "hello")
try:
    send(set(), "log", "no"); raise AssertionError
except PermissionError:
    pass
assert ports["log"] == ["hello"]
```

## Exam practice and answers

**Q1. Which system introduced demand paging?**
Atlas.

**Q2. What did the RC 4000 nucleus anticipate?**
The microkernel: minimal mechanisms, with the rest as processes exchanging messages.

**Q3. Why did later Mach-based systems move services back into the kernel?**
Message and protection-boundary costs were too high on the common paths.

**Q4. Name two BSD contributions still in daily use.**
The socket interface and the ideas of the fast file system.

### Experiments to run with your AI

*Prompt:* "Pick one feature of my operating system and trace it to the first system that had it, with sources." Check the sources yourself: confident history from an AI is often wrong in its details.
