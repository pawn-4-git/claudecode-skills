#!/usr/bin/env python3
"""Collect timestamp + git metadata for a source file.

Usage: collect_metadata.py <file-path>

Prints a JSON object with the absolute path, current timestamp, and the
last commit (hash / short hash / message / date) that touched the file,
plus whether the file currently has uncommitted changes. This lets a
generated report record *exactly which version of the code* it analyzed.
"""
import json
import os
import subprocess
import sys
import datetime


def run(cmd, cwd):
    try:
        return subprocess.check_output(
            cmd, cwd=cwd, stderr=subprocess.DEVNULL, text=True
        ).strip()
    except Exception:
        return None


def main():
    if len(sys.argv) != 2:
        print("Usage: collect_metadata.py <file-path>", file=sys.stderr)
        sys.exit(1)

    path = os.path.abspath(sys.argv[1])
    cwd = os.path.dirname(path)

    data = {
        "file": path,
        "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S %z"),
        "commit_hash": None,
        "commit_short": None,
        "commit_message": None,
        "commit_date": None,
        "is_dirty": None,
        "is_git_repo": False,
    }

    if not os.path.exists(path):
        print(json.dumps(data, ensure_ascii=False, indent=2))
        sys.exit(0)

    is_repo = run(["git", "rev-parse", "--is-inside-work-tree"], cwd) == "true"
    data["is_git_repo"] = is_repo

    if is_repo:
        data["commit_hash"] = run(["git", "log", "-1", "--format=%H", "--", path], cwd)
        data["commit_short"] = run(["git", "log", "-1", "--format=%h", "--", path], cwd)
        data["commit_message"] = run(["git", "log", "-1", "--format=%s", "--", path], cwd)
        data["commit_date"] = run(["git", "log", "-1", "--format=%ci", "--", path], cwd)
        status = run(["git", "status", "--porcelain", "--", path], cwd)
        data["is_dirty"] = bool(status)

    print(json.dumps(data, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
