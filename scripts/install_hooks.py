#!/usr/bin/env python3
"""Install versioned Git hooks for the LLM Wiki workflow."""

from __future__ import annotations

import os
import stat
import subprocess
from pathlib import Path


def git_output(*args: str) -> str:
    result = subprocess.run(
        ["git", *args],
        check=True,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return result.stdout.strip()


def make_executable(path: Path) -> None:
    current_mode = path.stat().st_mode
    executable_bits = stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH
    path.chmod(current_mode | executable_bits)


def main() -> int:
    repo_root = Path(git_output("rev-parse", "--show-toplevel"))
    os.chdir(repo_root)

    hook_path = repo_root / ".githooks" / "post-commit"
    if not hook_path.exists():
        raise FileNotFoundError(f"missing hook: {hook_path}")

    subprocess.run(["git", "config", "core.hooksPath", ".githooks"], check=True)
    make_executable(hook_path)

    print("Installed LLM Wiki hooks via core.hooksPath=.githooks")
    print(f"Prompt: {repo_root / '.llm-wiki' / 'PROMPT.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
