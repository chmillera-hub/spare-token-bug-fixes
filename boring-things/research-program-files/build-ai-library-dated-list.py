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
# Opus 5.5 pages moved into their own folder on 17 December 2026, so the history
# before the move sits under OLD_REL and the history after the move under LIB_REL.
OLD_REL = "1-research-click-here-first/ai-research-library"
LIB_REL = OLD_REL + "/opus-5.5"
DIRS = {OLD_REL, LIB_REL}
LIB = os.path.join(ROOT, LIB_REL)
SKIP = {"README.md", "index.md", "log.md", "discoveries-from-each-batch.md"}
START = "<!-- dated-list-start -->"
END = "<!-- dated-list-end -->"
ENV = dict(os.environ, TZ="America/Chicago")


def git(*args):
    return subprocess.check_output(["git", "-C", ROOT, *args], text=True, env=ENV)


root_commits = set(git("rev-list", "--max-parents=0", "HEAD").split())
added = {}
out = git("log", "--no-renames", "--diff-filter=A", "--format=C %H %at", "--name-only", "--", f"{OLD_REL}/*.md")
commit = stamp = None
for line in out.splitlines():
    if line.startswith("C "):
        _, commit, stamp = line.split()
        continue
    line = line.strip()
    if not line or os.path.dirname(line) not in DIRS:
        continue
    name = os.path.basename(line)
    # git log runs newest first, so the last value seen is the first time the file was added
    added[name] = (commit, int(stamp))

# Latest change to each existing page on each day, so pages that were revised
# (for example with a new prediction and alternative route section) show up
# under the day of the revision as well as under the day they were first added.
TZ6 = datetime.timezone(datetime.timedelta(hours=-6))
updated = {}
out = git("log", "--no-renames", "--diff-filter=M", "--format=C %H %at", "--name-only", "--", f"{OLD_REL}/*.md")
for line in out.splitlines():
    if line.startswith("C "):
        _, _c, stamp = line.split()
        continue
    line = line.strip()
    if not line or os.path.dirname(line) not in DIRS:
        continue
    name = os.path.basename(line)
    day = datetime.datetime.fromtimestamp(int(stamp), TZ6).date()
    key = (day, name)
    updated[key] = max(updated.get(key, 0), int(stamp))
status = git("status", "--porcelain", "--", f"{LIB_REL}/*.md")
for line in status.splitlines():
    if line[:2].strip() == "M":
        name = os.path.basename(line[3:].strip())
        day = datetime.datetime.fromtimestamp(int(datetime.datetime.now().timestamp()), TZ6).date()
        updated[(day, name)] = int(datetime.datetime.now().timestamp())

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
         "This list is sorted by day in Chicago time, with the newest at the top so a returning reader can see what is new since the last visit. Each day shows the pages revised that day first, newest change first, and then the pages first added that day. The [index](index.md) lists the same pages grouped by book and subject.", ""]
added_on = {}
for day, items in groups.items():
    for _, line in items:
        m = re.search(r"\]\(([^)]+\.md)\)", line)
        if m:
            added_on[m.group(1)] = day
for day in sorted(set(groups) | {d for d, _ in updated}, reverse=True):
    revised = sorted(((st, n) for (d, n), st in updated.items()
                      if d == day and n in pages), reverse=True)
    if revised:
        parts.append(f"### Revised {day.day} {day.strftime('%B %Y')} ({len(revised)} pages, newest change first):")
        parts.append("")
        parts.append("These pages were changed on this day after they were first added, for example with a new section that predicts or branches a story and compares it with what really happened.")
        parts.append("")
        parts.extend(lines.get(n) or f"- [{n[:-3].replace('-', ' ')}]({n})" for _, n in revised)
        parts.append("")
    if day in groups:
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
