#!/usr/bin/env python3
"""Rebuild the newest-first dated list of pages in the AI research library README.

Each page is grouped under the day it was first added, using the repository's
commit history in Chicago time. Pages added in the repository's first saved
commit were written on 14 or 15 December 2026, before the saved history
begins, so they are grouped together. Pages not committed yet count as today.
Run from anywhere inside the repository.
"""
import datetime
import os
import re
import subprocess

ROOT = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
LIB_REL = "1-research-click-here-first/ai-research-library"
LIB = os.path.join(ROOT, LIB_REL)
SKIP = {"README.md", "index.md", "log.md", "discoveries-from-each-batch.md"}
START = "<!-- dated-list-start -->"
END = "<!-- dated-list-end -->"
ENV = dict(os.environ, TZ="America/Chicago")


def git(*args):
    return subprocess.check_output(["git", "-C", ROOT, *args], text=True, env=ENV)


root_commits = set(git("rev-list", "--max-parents=0", "HEAD").split())
added = {}
out = git("log", "--diff-filter=A", "--format=C %H %at", "--name-only", "--", f"{LIB_REL}/*.md")
commit = stamp = None
for line in out.splitlines():
    if line.startswith("C "):
        _, commit, stamp = line.split()
        continue
    line = line.strip()
    if not line or "/" in line[len(LIB_REL) + 1:]:
        continue
    name = os.path.basename(line)
    # git log runs newest first, so the last value seen is the first time the file was added
    added[name] = (commit, int(stamp))

pages = sorted(f for f in os.listdir(LIB) if f.endswith(".md") and f not in SKIP)
now = int(datetime.datetime.now().timestamp())

index_text = open(os.path.join(LIB, "index.md"), encoding="utf-8").read()
lines = {}
for m in re.finditer(r"^- \[(.+?)\]\(([^)]+\.md)\)(.*)$", index_text, re.M):
    lines[m.group(2)] = m.group(0)

groups = {}
early = []
for f in pages:
    line = lines.get(f) or f"- [{f[:-3].replace('-', ' ')}]({f})"
    commit, stamp = added.get(f, (None, now))
    if commit in root_commits:
        early.append(line)
        continue
    day = datetime.datetime.fromtimestamp(stamp, datetime.timezone(datetime.timedelta(hours=-6))).date()
    groups.setdefault(day, []).append((stamp, line))

parts = [START, "", "## Pages with the newest at the top:", "",
         "This list is sorted by the day each page was first added, in Chicago time, with the newest pages at the top so a returning reader can see what is new since the last visit. The [index](index.md) lists the same pages grouped by book and subject.", ""]
for day in sorted(groups, reverse=True):
    items = sorted(groups[day], key=lambda x: x[0], reverse=True)
    parts.append(f"### Added {day.day} {day.strftime('%B %Y')} ({len(items)} pages):")
    parts.append("")
    parts.extend(line for _, line in items)
    parts.append("")
if early:
    parts.append(f"### Added 14 or 15 December 2026, before the repository's saved history begins ({len(early)} pages):")
    parts.append("")
    parts.append("These pages were written during the library's first two days. The repository's saved history starts on the morning of 15 December 2026, so these pages can't be split by day.")
    parts.append("")
    parts.extend(early)
    parts.append("")
parts.append(END)
block = "\n".join(parts)

readme_path = os.path.join(LIB, "README.md")
readme = open(readme_path, encoding="utf-8").read()
if START in readme and END in readme:
    readme = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, readme, flags=re.S)
else:
    marker = "## Purpose of the library:"
    assert marker in readme
    readme = readme.replace(marker, block + "\n\n" + marker, 1)
open(readme_path, "w", encoding="utf-8").write(readme)
print(f"dated list rebuilt: {sum(len(v) for v in groups.values())} dated pages, {len(early)} early pages")
