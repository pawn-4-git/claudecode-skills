#!/usr/bin/env python3
"""Collect timestamp + git metadata for a source file.

Usage: collect_metadata.py <file-path> [--output json|text]

Prints the absolute path, current timestamp, and the last commit
(hash / short hash / message / date) that touched the file, plus whether
the file currently has uncommitted changes. This lets a generated report
record *exactly which version of the code* it analyzed.

Untracked files count as dirty even when they are ignored. The commit fields
are null when HEAD does not contain the file, so a file recreated after its
deletion is not attributed to an old commit.

is_dirty is true/false only when `git status` succeeded; it stays null
when the file is outside a git repository or the status could not be read.
"""
import argparse
import datetime
import json
import os
import subprocess
import sys


def run(cmd, cwd):
    """Run a command and return stripped stdout, or None if it failed."""
    try:
        return subprocess.check_output(
            cmd,
            cwd=cwd,
            stderr=subprocess.DEVNULL,
            # git writes UTF-8; the default locale encoding (e.g. cp932 on Windows)
            # would garble it or raise.
            encoding="utf-8",
            errors="replace",
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def collect(path):
    path = os.path.abspath(path)
    cwd = os.path.dirname(path)

    data = {
        "file": path,
        "generated_at": datetime.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %z"),
        "commit_hash": None,
        "commit_short": None,
        "commit_message": None,
        "commit_date": None,
        "is_dirty": None,
        "is_git_repo": False,
    }

    if not os.path.exists(path):
        return data

    is_repo = run(["git", "rev-parse", "--is-inside-work-tree"], cwd) == "true"
    data["is_git_repo"] = is_repo

    if is_repo:
        # --literal-pathspecs below: without it, `[`, `*` or `?` in a directory name
        # is a wildcard and can match another file.
        # `git log -- path` also finds commits of a deleted file at the same path.
        in_head = run(["git", "cat-file", "-e", "HEAD:./" + os.path.basename(path)], cwd) is not None
        if in_head:
            for key, fmt in (
                ("commit_hash", "%H"),
                ("commit_short", "%h"),
                ("commit_message", "%s"),
                ("commit_date", "%ci"),
            ):
                data[key] = run(
                    [
                        "git", "--literal-pathspecs", "-c", "i18n.logOutputEncoding=UTF-8",
                        "log", "-1", "--format=" + fmt, "--", path,
                    ],
                    cwd,
                ) or None
        # Plain porcelain output omits ignored files (and untracked ones, depending on
        # the user's config), which would make a never-committed file look clean.
        status = run(
            [
                "git", "--literal-pathspecs", "status", "--porcelain",
                "--untracked-files=all", "--ignored", "--", path,
            ],
            cwd,
        )
        # None means git status failed: keep it unknown instead of reporting "clean".
        data["is_dirty"] = None if status is None else bool(status)

    return data


def format_text(data):
    def show(value):
        return "-" if value is None else str(value).lower() if isinstance(value, bool) else str(value)

    return "\n".join(f"{key}: {show(value)}" for key, value in data.items())


def main():
    parser = argparse.ArgumentParser(
        description="Collect timestamp and git metadata for a source file."
    )
    parser.add_argument("file", help="path of the file to inspect")
    parser.add_argument(
        "--output",
        choices=["json", "text"],
        default="json",
        help="output format (default: json)",
    )
    args = parser.parse_args()

    # Keep non-ASCII paths and messages printable on any console encoding.
    sys.stdout.reconfigure(encoding="utf-8")

    data = collect(args.file)
    if args.output == "json":
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print(format_text(data))


if __name__ == "__main__":
    main()
