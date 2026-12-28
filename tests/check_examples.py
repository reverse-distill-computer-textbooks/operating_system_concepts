"""Compile and run the Python and C examples in the chapter Markdown.

The C examples use POSIX and Linux calls, so run this on Linux, for example:
    docker run --rm -v <repo>:/repo:ro -w /repo <image with gcc and python3> python3 tests/check_examples.py

A block fenced `python` or `c` is run and must exit with status 0 (they assert their own results).
A block fenced `c,norun` or `python,norun` is only compiled: it is a fragment of a failure or
needs hardware or privileges. Other fences (`text`, `sh`, `asm`, `pseudo`) are not checked.
"""
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
FENCE = re.compile(r"^```(python|c)(,norun)?[ \t]*\n(.*?)^```[ \t]*$", re.M | re.S)


def check(language, run, code, where):
    with tempfile.TemporaryDirectory() as folder:
        work = Path(folder)
        if language == "python":
            compile(code, where, "exec")
            command = [sys.executable, "-I", "-c", code]
        else:
            source = work / "example.c"
            source.write_text(code, encoding="utf-8")
            subprocess.run(["gcc", "-std=gnu17", "-Wall", "-Wextra", "-Werror", "-pthread", "-O1",
                            "-o", str(work / "example"), str(source), "-lm"], check=True, timeout=60)
            command = [str(work / "example")]
        if run:
            subprocess.run(command, cwd=work, check=True, timeout=30, stdout=subprocess.DEVNULL)


def main():
    counts, failures = {}, []
    for path in sorted((ROOT / "chapters").glob("*.md")):
        for number, match in enumerate(FENCE.finditer(path.read_text(encoding="utf-8")), 1):
            language, norun, code = match.groups()
            where = f"{path.name} example {number} ({language})"
            try:
                check(language, not norun, code, where)
            except (SyntaxError, OSError, subprocess.SubprocessError) as error:
                failures.append(where)
                print("FAIL", where, error, flush=True)
                continue
            kind = language + (" compiled only" if norun else " run")
            counts[kind] = counts.get(kind, 0) + 1
    print(", ".join(f"{n} {kind}" for kind, n in sorted(counts.items())))
    if failures:
        raise SystemExit(f"{len(failures)} failed")


if __name__ == "__main__":
    main()
