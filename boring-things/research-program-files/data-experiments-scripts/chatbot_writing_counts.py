"""Counts how many new words and pages each chatbot added to the AI research library.

Run: PYTHONHASHSEED=0 python3 chatbot_writing_counts.py PATH_TO_FULL_CLONE [CUTOFF]
The clone needs its full history (no --depth) because the dates are read from the commits.
CUTOFF is a Chicago time such as 2026-12-28T09:00 and later commits are ignored.

A page counts once on the day it first arrives. Index pages and joined copies and source
books are skipped. Wording counts as new when its run of eight words has not appeared
earlier in the library or in the source books. A page counts when it has at least 60 words
and at least 30 percent of its wording is new. Edits to older pages are not counted.
"""
import collections
import os
import re
import subprocess
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

import numpy as np

REPO = sys.argv[1]
ZONE = ZoneInfo("America/Chicago")
CUTOFF = datetime.fromisoformat(sys.argv[2] if len(sys.argv) > 2 else "2026-12-28T09:00").replace(tzinfo=ZONE)
LIB = "1-research-click-here-first/ai-research-library/"
SKIP_PATH = re.compile(r"all-pages-in-parts|one-file|lists-by-day|/scripts/|source-texts|legal-sources|downloads?/"
                       r"|find-your-page|master-index|table-of-contents", re.I)
SKIP_NAME = re.compile(r"^(readme|index|log|discoveries.*|contents|all[- ].*|.*one[- ]file.*)\.(md|txt)$", re.I)
WORD = re.compile(rb"[a-z0-9']+")
POWERS = np.array([pow(1000003, k, 2**64) for k in range(8)], dtype=np.uint64)


def git(*args):
    return subprocess.run(["git", "-C", REPO, *args], capture_output=True, check=True).stdout.decode("utf8", "replace")


def chatbot(path):
    rest = path[len(LIB):]
    if rest.startswith("astra-6.3/"):
        return "Astra"
    if rest.startswith("Gemini Neon/"):
        return "Gemini"
    return "Opus"  # Opus 5.5 and 5.6 together and the early pages from before the folders were split


def wanted(path):
    return (path.lower().endswith((".md", ".txt")) and not SKIP_PATH.search(path)
            and not SKIP_NAME.match(os.path.basename(path)))


reader = subprocess.Popen(["git", "-C", REPO, "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)


def read(sha):
    reader.stdin.write((sha + "\n").encode())
    reader.stdin.flush()
    head = reader.stdout.readline().split()
    if len(head) < 3:
        return b""
    data = reader.stdout.read(int(head[2]))
    reader.stdout.read(1)
    return data


def runs_of_eight(data):
    words = WORD.findall(data.lower())
    if len(words) < 8:
        return len(words), np.zeros(0, np.uint64)
    ids = np.array([hash(w) & 0xFFFFFFFFFFFFFFFF for w in words], dtype=np.uint64)
    n = len(ids) - 7
    total = np.zeros(n, np.uint64)
    for k in range(8):
        total += ids[k:k + n] * POWERS[k]
    return len(words), total


# every added or changed page in the order it arrived
events, commit = [], None
tokens = git("log", "--reverse", "--no-merges", "--raw", "--no-abbrev", "--no-renames", "-z",
             "--format=@@%ct", "HEAD", "--", LIB).split("\0")
i = 0
while i < len(tokens):
    token = tokens[i].strip("\n")
    if token.startswith("@@"):
        commit = datetime.fromtimestamp(int(token[2:]), ZONE)
    else:
        match = re.match(r":\d+ \d+ \w+ (\w+) ([AM])", token)
        if match:
            events.append((commit, match[1], match[2], tokens[i + 1]))
        if re.match(r":\d+ ", token):
            i += 1
    i += 1

hashes, owners, pages, seen = [], [], [None], set()
for line in git("ls-tree", "-r", "-z", "HEAD", "--", LIB + "source-texts").split("\0"):
    if line and line.lower().endswith((".txt", ".md")):
        _, runs = runs_of_eight(read(line.split()[2]))
        hashes.append(runs)
        owners.append(np.zeros(len(runs), np.int32))
for when, sha, status, path in events:
    if not wanted(path) or sha in seen or when >= CUTOFF:
        continue
    seen.add(sha)
    count, runs = runs_of_eight(read(sha))
    owners.append(np.full(len(runs), len(pages), np.int32))
    hashes.append(runs)
    pages.append((when, chatbot(path), status, count))
hashes, owners = np.concatenate(hashes), np.concatenate(owners)
_, first = np.unique(hashes, return_index=True)
fresh = np.bincount(owners[first], minlength=len(pages))
rows = [(p[0], p[1], int(fresh[k])) for k, p in enumerate(pages)
        if p and p[2] == "A" and p[3] >= 60 and fresh[k] >= 0.3 * p[3]]


def window(name, start, end):
    start, end = (datetime.fromisoformat(x).replace(tzinfo=ZONE) for x in (start, end))
    hours = (end - start).total_seconds() / 3600
    print(f"\n{name}: {hours:.0f} hours")
    for bot in ("Opus", "Astra", "Gemini", "All three"):
        part = [r for r in rows if start <= r[0] < end and bot in (r[1], "All three")]
        words = sum(r[2] for r in part)
        busy = len({r[0].strftime("%j%H") for r in part})
        print(f"  {bot:9} words {words:>9} words per day {words * 24 / hours:>9.0f} pages {len(part):>5} "
              f"pages per day {len(part) * 24 / hours:>5.0f} clock hours with an upload {busy} of {hours:.0f}")


window("Before", "2026-12-19", "2026-12-23T19:00")
window("After", "2026-12-23T19:00", "2026-12-28T09:00")
window("Longer before", "2026-12-17", "2026-12-23T19:00")
window("Everything before", "2026-12-14", "2026-12-23T19:00")
window("Last 24 hours", "2026-12-27T09:00", "2026-12-28T09:00")
print()
days = collections.defaultdict(collections.Counter)
for when, bot, words in rows:
    days[when.strftime("%Y-%m-%d")].update({bot: words, "All three": words, "pages": 1})
for day in sorted(days):
    print(day, dict(days[day]))
