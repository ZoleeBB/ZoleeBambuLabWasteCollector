#!/usr/bin/env python3
"""Version selection for verified main merges (read-only)."""
import json
import os
import re
import subprocess
from pathlib import Path

STABLE = re.compile(r"v(\d+)\.(\d+)\.(\d+)\Z")


def next_tag(tags):
    versions = [tuple(map(int, m.groups())) for t in tags if (m := STABLE.fullmatch(t))]
    if not versions:
        return "v0.1.0"
    major, minor, patch = max(versions)
    patch += 1
    if patch > 9:
        patch = 0
        minor += 1
    if minor > 9:
        minor = 0
        major += 1
    if major > 9:
        raise ValueError("Version range exhausted (v9.9.9)")
    return f"v{major}.{minor}.{patch}"


def merge_pr(pulls, repo, sha):
    matched = [p for p in pulls if p.get("merged_at") and
               p.get("merge_commit_sha") == sha and
               p.get("base", {}).get("ref") == "main" and
               p.get("base", {}).get("repo", {}).get("full_name") == repo]
    if len(matched) > 1:
        raise ValueError("Ambiguous PR association")
    return matched[0]["number"] if matched else None


def command(*args):
    return subprocess.check_output(args, text=True).strip()


def main():
    sha = os.environ["GITHUB_SHA"]
    repo = os.environ["GITHUB_REPOSITORY"]
    event, ref = os.environ["GITHUB_EVENT_NAME"], os.environ["GITHUB_REF"]
    pr = None
    tag = "v0.1.0-ci.g" + sha[:8]
    publish = False
    if event == "push" and ref == "refs/heads/main":
        pulls = json.loads(command("gh", "api", f"repos/{repo}/commits/{sha}/pulls"))
        pr = merge_pr(pulls, repo, sha)
        if pr:
            tags = command("git", "tag", "--list").splitlines()
            same = [t for t in tags if STABLE.fullmatch(t) and
                    command("git", "rev-list", "-n", "1", t) == sha]
            if len(same) > 1:
                raise ValueError("Multiple stable tags for the same commit")
            tag = same[0] if same else next_tag(tags)
            publish = True
    Path("firmware/include/build_version.hpp").write_text(
        '#pragma once\n#define WC_VERSION "' + tag[1:] + '"\n', encoding="utf-8")
    with open(os.environ["GITHUB_OUTPUT"], "a") as out:
        print(f"tag={tag}\npublish={'true' if publish else 'false'}\npr={pr or ''}", file=out)
    print(f"Build version: {tag}; publish: {publish}; merged PR: {pr}")


if __name__ == "__main__":
    main()
