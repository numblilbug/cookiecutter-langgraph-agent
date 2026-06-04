"""Post-generation hook: uv lock/sync, Cursor skills, git init."""

import subprocess
import sys
from pathlib import Path

PROJECT_DIR = Path.cwd()


def run(cmd: list[str], *, required: bool = True) -> bool:
    print(f"  $ {' '.join(cmd)}")
    result = subprocess.run(cmd, cwd=PROJECT_DIR)
    if result.returncode != 0:
        msg = f"Command failed (exit {result.returncode}): {' '.join(cmd)}"
        if required:
            print(msg, file=sys.stderr)
            sys.exit(result.returncode)
        print(f"Warning: {msg}", file=sys.stderr)
        return False
    return True


print("\nPost-generation setup\n")

run(["uv", "lock"])
run(["uv", "sync", "--all-groups"])

print("\nInitializing git repository…\n")
run(["git", "init"])
run(["git", "add", "."])
run(["git", "commit", "-m", "Initial commit from cookiecutter template"])

print("\nInstalling langchain-skills for Cursor (gitignored)…\n")
run(
    [
        "npx",
        "skills",
        "add",
        "langchain-ai/langchain-skills",
        "--skill",
        "*",
        "--yes",
        "--agent",
        "cursor",
    ],
    required=False,
)

print("\nDone! Next steps:")
print(f"  cd {PROJECT_DIR.name}")
print("  cp .env.example .env")
