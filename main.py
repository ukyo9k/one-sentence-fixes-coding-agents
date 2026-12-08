#!/usr/bin/env python3
"""Write one system-prompt line for AI coding agents to /output/entry.txt.

The line targets the broken verification loop: an agent that fixes code
and declares the task done without ever re-running the failing test.
"""

LINE = (
    "After every fix, re-run the test that failed and paste its passing "
    "output before calling the task done."
)


def main() -> None:
    path = "/output/entry.txt"
    data = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    # Write only the file; never touch the /output mount point itself.
    with open(path, "wb") as f:
        f.write(data)
    # Re-read and assert the written bytes match exactly.
    with open(path, "rb") as f:
        written = f.read()
    assert written == data, "written bytes do not match the intended line"
    print(f"wrote {len(written)} bytes to {path}: {LINE!r}")


if __name__ == "__main__":
    main()
