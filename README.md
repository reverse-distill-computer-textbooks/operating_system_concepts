# Operating System Concepts: study notes

Original notes for computer science students taking a course on Abraham Silberschatz, Peter Baer Galvin and Greg Gagne, *Operating System Concepts*. They explain why each mechanism exists, what it costs and when to use it, then how it works, with small examples, experiments to run with an AI assistant and exam questions with answers.

Sections are numbered as in the 10th edition. Places where later systems differ from the book are marked in the text. This is an independent companion, not a reproduction of the book.

## Read online

Serve the repository root (`uv run python -m http.server 8000`, then http://localhost:8000) or read the Markdown on GitHub. The reader loads its Markdown and highlighting libraries from a CDN, so it needs internet access.

## Bring your own textbook

**Show original** opens your own copy beside the notes and follows the section you are reading. Put the files in `textbooks/` (ignored by git) under these names:

| Edition | File name |
| --- | --- |
| 5th (1998, DjVu) | `OSC_5th_Ed_1998.djvu` |
| 7th (2004, scan) | `OSC_7th_Ed_2004.pdf` |
| 8th (2008, scan) | `OSC_8th_Ed_2008.pdf` |
| 9th (2012) | `OSC_9th_Ed_2012.pdf` |
| 10th (2018) | `OSC_10th_Ed_2018.pdf` |

The page numbers fit those particular copies. After changing a `##` heading or using other copies, run `uv run scripts/build_textbook_map.py`. The 6th edition is not linked, because the local copies were slide decks and not the book. Older editions do not cover every topic, and the reader says so.

## Contents

- [1. Introduction](chapters/01.md)
- [2. Operating-System Structures](chapters/02.md)
- [3. Processes](chapters/03.md)
- [4. Threads and Concurrency](chapters/04.md)
- [5. CPU Scheduling](chapters/05.md)
- [6. Synchronization Tools](chapters/06.md)
- [7. Synchronization Examples](chapters/07.md)
- [8. Deadlocks](chapters/08.md)
- [9. Main Memory](chapters/09.md)
- [10. Virtual Memory](chapters/10.md)
- [11. Mass-Storage Structure](chapters/11.md)
- [12. I/O Systems](chapters/12.md)
- [13. File-System Interface](chapters/13.md)
- [14. File-System Implementation](chapters/14.md)
- [15. File-System Internals](chapters/15.md)
- [16. Security](chapters/16.md)
- [17. Protection](chapters/17.md)
- [18. Virtual Machines](chapters/18.md)
- [19. Networks and Distributed Systems](chapters/19.md)
- [20. The Linux System](chapters/20.md)
- [21. Windows](chapters/21.md)
- [Appendix: influential systems, BSD and Mach](chapters/appendix.md)

## Checking the examples

The C examples use POSIX and Linux calls. On Linux, with `gcc` and `python3`:

```sh
python3 tests/check_examples.py
```

Every `python` and `c` block is compiled and run. They are simulations and user-space illustrations, not kernel code. The experiments are prompts, and are not run by the checker.

## References

- [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/)
- [MIT xv6](https://github.com/mit-pdos/xv6-riscv)
- [Linux kernel documentation](https://docs.kernel.org/)
- [Windows developer documentation](https://learn.microsoft.com/en-us/windows/)
