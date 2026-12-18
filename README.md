# bash2shell

A minimal proof-of-concept demonstrating interactive shell acquisition via direct system call invocation.

## Overview

`bash2shell` shows how a Python process can obtain an interactive shell with a single syscall-backed operation. No memory corruption, no ROP chain, no shellcode — the exploit simply hands control to `/bin/bash` through the kernel interface.

## Requirements

- Python 3.6+
- A POSIX-compatible system with `/bin/bash` installed

## Usage

```bash
git clone https://github.com/AmriaLin/bash2shell.git
cd bash2shell
python3 exp.py
```

On success, an interactive bash session is returned on the current terminal.

## How it works

1. Resolve the target binary path (`/bin/bash`).
2. Issue the system call with the target path as its argument.
3. The kernel replaces the current execution flow and transfers control to the spawned shell.

That is all. The syscall layer does exactly what it was designed to do.

## Disclaimer

Provided for educational and humorous purposes only. Use it responsibly.

<!-- Try to find the flag! -->
