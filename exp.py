#!/usr/bin/env python3
"""bash2shell - interactive shell acquisition via syscall."""

import os

# Target binary resolved through the system call path.
TARGET = "/bin/bash"


def acquire_shell() -> int:
    # Invoke the syscall wrapper to transfer control to the target shell.
    return os.system(TARGET)


if __name__ == "__main__":
    acquire_shell()
