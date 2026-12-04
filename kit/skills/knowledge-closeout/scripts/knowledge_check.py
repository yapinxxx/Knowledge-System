#!/usr/bin/env python3
"""Read-only health check for a knowledge repo.

Reports, for Markdown docs in the repo (skills/, archive/, templates/ excluded by default):
  - missing front matter (status / verified)
  - `verified` older than --days (default 90) for status: current
  - temporary docs (status: temporary) with their `expires` event, to check by hand
  - superseded docs without superseded_by
  - broken relative links (Markdown links to files that do not exist)
lists every PR/issue reference found in WORK.md, so their status can be checked in the tracker,
counts the commits the owner has not reviewed yet (since the git tag `reviewed`),
and, if --skill-links is given, checks that the skill symlinks still point into this repo.

Usage (from the repo root):
  python3 -I skills/knowledge-closeout/scripts/knowledge_check.py \
      [--days 90] [--path FILE ...] [--skill-links DIR]
Environment: KNOWLEDGE_SKILL_LINKS can set the default for --skill-links.
Exit code is 0; this only reports. Standard library only, no network.
"""
import argparse
import datetime as dt
import os
import re
import subprocess
import sys
from urllib.parse import unquote

LINK = re.compile(r'(?<!!)\[[^\]]*\]\((<[^>]+>|[^)\s]+)\)|!\[[^\]]*\]\((<[^>]+>|[^)\s]+)\)')
# Matches "#123" and "org/repo#123".
REF = re.compile(r'([\w.-]+/[\w.-]+)?#(\d{2,6})\b')
SKIP_DIRS = {".git", "skills", "archive", "templates"}
# Index and rule files at the repo root: exempt from the header rule.
SKIP_ROOT_FILES = {"README.md", "README.fs-TW.md", "USER-GUIDE.md", "USER-GUIDE.fs-TW.md",
                   "CLEANUP.md", "WORK.md"}


def repo_root():
    here = os.path.abspath(os.path.dirname(__file__))
    return os.path.abspath(os.path.join(here, "..", "..", ".."))


def front_matter(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end < 0:
        return None
    fields = {}
    for line in text[4:end].splitlines():
        if ":" in line and not line.lstrip().startswith("#"):
            key, val = line.split(":", 1)
            # A comment is "# text" after a space; "PR #123" or "#123" is a value, not a comment.
            fields[key.strip()] = re.split(r"\s#(?:\s|$)", " " + val, maxsplit=1)[0].strip()
    return fields


def md_files(root, paths):
    if paths:
        return [os.path.abspath(p) for p in paths]
    out = []
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        out += [os.path.join(d, f) for f in files
                if f.endswith(".md") and not (d == root and f in SKIP_ROOT_FILES)]
    return sorted(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=90)
    ap.add_argument("--path", nargs="*")
    ap.add_argument("--skill-links", default=os.environ.get("KNOWLEDGE_SKILL_LINKS"),
                    help="directory where the skills are symlinked for the agent")
    args = ap.parse_args()
    root = repo_root()
    today = dt.date.today()
    rel = lambda p: os.path.relpath(p, root)
    problems = {"no header": [], "stale": [], "temporary": [], "superseded w/o target": [], "broken link": []}

    for f in md_files(root, args.path):
        text = open(f, encoding="utf-8").read()
        fm = front_matter(text)
        if fm is None or "status" not in fm:
            problems["no header"].append(rel(f))
        else:
            status = fm.get("status", "")
            ver = fm.get("verified", "")
            if status == "current":
                try:
                    age = (today - dt.date.fromisoformat(ver)).days
                    if age > args.days:
                        problems["stale"].append(f"{rel(f)} (verified {ver}, {age} days)")
                except ValueError:
                    problems["stale"].append(f"{rel(f)} (no valid verified date)")
            if status == "temporary":
                problems["temporary"].append(f"{rel(f)} (expires: {fm.get('expires') or '?'})")
            if status == "superseded" and not fm.get("superseded_by"):
                problems["superseded w/o target"].append(rel(f))
        d = os.path.dirname(f)
        for m in LINK.finditer(text):
            target = (m.group(1) or m.group(2)).strip("<>")
            if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                continue
            path = unquote(target.split("#")[0])
            if path and not os.path.exists(os.path.normpath(os.path.join(d, path))):
                problems["broken link"].append(f"{rel(f)} -> {target}")

    for name, items in problems.items():
        print(f"## {name}: {len(items)}")
        for i in items:
            print(f"  - {i}")

    work = os.path.join(root, "WORK.md")
    if os.path.exists(work):
        refs = sorted({(m.group(1) or "?", int(m.group(2)))
                       for m in REF.finditer(open(work, encoding="utf-8").read())})
        print(f"## PR/issue references in WORK.md (check in the tracker): {len(refs)}")
        for repo, num in refs:
            print(f"  - {repo}#{num}")

    print_unreviewed(root)
    if args.skill_links:
        print_skill_links(root, os.path.expanduser(args.skill_links))
    return 0


def print_skill_links(root, link_dir):
    """The skills reach the agent through symlinks; a moved or renamed repo breaks them silently."""
    broken = []
    skills = os.path.join(root, "skills")
    for name in sorted(os.listdir(skills)) if os.path.isdir(skills) else []:
        link = os.path.join(link_dir, name)
        want = os.path.realpath(os.path.join(skills, name))
        if not os.path.islink(link):
            broken.append(f"{name}: no link in {link_dir}")
        elif os.path.realpath(link) != want:
            broken.append(f"{name}: points to {os.readlink(link)}, not {want}")
    print(f"## skill links: {'OK' if not broken else 'BROKEN - tell the owner'}")
    for b in broken:
        print(f"  - {b}")


def print_unreviewed(root):
    """Commits since the tag `reviewed`, for the owner's weekly review."""
    def git(*a):
        r = subprocess.run(["git", "-C", root, *a], capture_output=True, text=True)
        return r.stdout.strip() if r.returncode == 0 else None
    if git("rev-parse", "--verify", "-q", "HEAD") is None:
        return
    base = "reviewed" if git("rev-parse", "--verify", "-q", "refs/tags/reviewed") else None
    log = git("log", "--format=%h %ad %s", "--date=short", f"{base}..HEAD" if base else "HEAD") or ""
    lines = [l for l in log.splitlines() if l]
    since = "since tag `reviewed`" if base else "no tag `reviewed` yet, so all commits"
    print(f"## unreviewed commits ({since}): {len(lines)}")
    for l in lines:
        print(f"  - {l}")


if __name__ == "__main__":
    sys.exit(main())
