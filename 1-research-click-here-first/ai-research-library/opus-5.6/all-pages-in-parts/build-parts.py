# Joins every reading page of the research folder into plain text parts of about 20 MB each.
# The parts are written next to this script and nothing outside of this folder is changed.
# How to run it: python3 build-parts.py
import glob, os, subprocess, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__))
TOP = subprocess.run(["git", "-C", HERE, "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
RESEARCH = "1-research-click-here-first/"
RAW = "https://raw.githubusercontent.com/chmillera-hub/spare-token-bug-fixes/main/"
LIMIT = 20_000_000  # bytes in one part. GitHub refuses any single file over 100 MB
BULK = (RESEARCH + "gpt-4o-conversations/",)  # about 230 MB of chat logs so only the folder pages go in
def keep(p):
    if not p.startswith(RESEARCH) or "/all-pages-in-parts/" in p: return False
    if p.startswith(BULK) and not p.endswith(("README.md", "index.md")): return False
    return p.endswith(".md") or (p.endswith(".txt") and os.path.getsize(os.path.join(TOP, p)) <= 100_000)
names = subprocess.run(["git", "-C", TOP, "-c", "core.quotePath=false", "ls-files"], capture_output=True, text=True).stdout.split("\n")
pages = sorted(p for p in names if p and os.path.exists(os.path.join(TOP, p)) and keep(p))
for old in glob.glob(os.path.join(HERE, "part-*.txt")): os.remove(old)
parts, buf, size, first = [], [], 0, None
def flush(last):
    global buf, size, first
    if not buf: return
    name = "part-%02d.txt" % (len(parts) + 1)
    with open(os.path.join(HERE, name), "w", encoding="utf-8") as f: f.write("".join(buf))
    parts.append((name, size, len(buf), first, last)); buf, size, first = [], 0, None
prev = None
for p in pages:
    text = open(os.path.join(TOP, p), encoding="utf-8", errors="ignore").read().rstrip()
    block = "=" * 80 + "\nFILE: " + p + "\nDOWNLOAD: " + RAW + urllib.parse.quote(p) + "\n" + "=" * 80 + "\n\n" + text + "\n\n"
    n = len(block.encode("utf-8"))
    if size and size + n > LIMIT: flush(prev)
    if first is None: first = p
    buf.append(block); size += n; prev = p
flush(prev)
short = lambda p: "/".join(p.split("/")[1:3]) if p.count("/") > 1 else p
o = ["# Every reading page in parts that are small enough to open:", "",
     "These plain text files hold every reading page in the research folder joined end to end so that a person or a chatbot can download all of the writing in a few pieces. There's one big file like it in another folder and that one's getting close to the size that GitHub will refuse so these are cut into parts of about 20 million letters each.", "",
     "Each page starts with a line of equals signs and then says which file it was. The pages were written by AI chatbots and nobody checks each one before it goes up. The gpt-4o chat logs aren't in here because they're about 230 million letters all by themselves.", "", "## The parts:", ""]
for name, s, n, a, b in parts:
    o.append("- [%s](%s) has %d pages and it's about %.1f million letters long. It goes from `%s` to `%s`." % (name, name, n, s / 1e6, short(a).replace(",", ""), short(b).replace(",", "")))
o += ["", "## How it's made:", "", "- [The small program](build-parts.py) that joins the pages. It only writes in this folder.", ""]
open(os.path.join(HERE, "README.md"), "w", encoding="utf-8").write("\n".join(o))
print(len(pages), "pages in", len(parts), "parts", [round(x[1] / 1e6, 1) for x in parts])
