# Rebuilds the download helper files in this folder.
# Run from the top folder of the repository:  python3 boring-things/download-everything/build-download-files.py
# Add --lists-only to rebuild only the map (file-list.json and file-list.txt and llms.txt) and leave the joined text files as they are.
# Use --lists-only for now because on 28 December 2026 the single joined text file would have grown to about 147 MB and GitHub refuses any file over 100 MB.
# The script reads the list of tracked files from git and writes four files next to this script:
#   file-list.json  file-list.txt  research-pages-all-in-one.txt  llms.txt
# and a set of files named everything-in-one-part-1.md and everything-in-one-part-2.md and so on which join nearly all the written text of the repository for upload to a chatbot
# plus a short guide named everything-in-one.md that lists the parts. Each part stays under 40 MB because GitHub warns about files over 50 MB and many chatbots refuse very large uploads.
import subprocess, json, os, sys, re, datetime, urllib.parse, glob

LISTS_ONLY = "--lists-only" in sys.argv

OWNER_REPO = "chmillera-hub/spare-token-bug-fixes"
RAW = "https://raw.githubusercontent.com/" + OWNER_REPO + "/main/"
BLOB = "https://github.com/" + OWNER_REPO + "/blob/main/"
SITE = "https://chmillera-hub.github.io/spare-token-bug-fixes/"
LIVE = "https://api.github.com/repos/" + OWNER_REPO + "/git/trees/main?recursive=1"  # always current and needs no rebuild
ZIP = "https://github.com/" + OWNER_REPO + "/archive/refs/heads/main.zip"
HERE = "boring-things/download-everything/"
RESEARCH = "1-research-click-here-first/"
GENERATED = {HERE + n for n in ("file-list.json", "file-list.txt", "research-pages-all-in-one.txt", "llms.txt", "everything-in-one.md")}
GPT4O = RESEARCH + "gpt-4o-conversations/"  # the gpt-4o conversations are about 230 MB of text so only the folder pages go into the joined files
LIBRARY = RESEARCH + "ai-research-library/opus-5.5/"  # the AI research library may grow to 100 MB of text so only the folder pages go into the joined files
def gpt4o_bulk(p): return (p.startswith(GPT4O) or p.startswith(LIBRARY)) and not (p.endswith("README.md") or p.endswith("index.md"))
SMALL_TEXT_LIMIT = 100_000  # bytes; larger .txt files are data files and stay out of the all-in-one file

def q(p): return urllib.parse.quote(p)

def title_of(path):
    if path.endswith(".md"):
        with open(path, encoding="utf-8", errors="ignore") as f:
            for line in f:
                if line.startswith("# "): return line[2:].strip()
    return os.path.basename(path)

def is_generated(p): return p in GENERATED or p.startswith(HERE + "everything-in-one-part-")
paths = sorted(p for p in subprocess.run(["git", "-c", "core.quotePath=false", "ls-files"], capture_output=True, text=True).stdout.split("\n") if p and not is_generated(p) and os.path.exists(p))
today = datetime.date.today().isoformat()
files = []
for p in paths:
    ext = p.rsplit(".", 1)[-1].lower() if "." in os.path.basename(p) else ""
    files.append({"path": p, "title": title_of(p), "bytes": os.path.getsize(p), "type": ext,
                  "area": "research" if p.startswith(RESEARCH) else ("boring-things" if p.startswith("boring-things/") else "top"),
                  "raw_url": RAW + q(p), "page_url": BLOB + q(p)})

json.dump({"repository": "https://github.com/" + OWNER_REPO, "website": SITE, "zip_of_everything": ZIP,
           "raw_url_pattern": RAW + "<path>", "live_file_list": LIVE, "built_on": today, "file_count": len(files),
           "total_bytes": sum(f["bytes"] for f in files), "files": files},
          open(HERE + "file-list.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)

with open(HERE + "file-list.txt", "w", encoding="utf-8") as f:
    for x in files: f.write(x["raw_url"] + "\n")

# One text file that holds every reading page in the research folder
picked = [x for x in files if x["area"] == "research" and not gpt4o_bulk(x["path"]) and (x["type"] == "md" or (x["type"] == "txt" and x["bytes"] <= SMALL_TEXT_LIMIT))]
left_out = [x for x in files if x["area"] == "research" and x not in picked and not gpt4o_bulk(x["path"])]
if LISTS_ONLY:
    with open(HERE + "research-pages-all-in-one.txt", encoding="utf-8") as f: head = f.read(1500)
    joined_pages = re.search(r"This file holds (\d+) pages", head).group(1)
    joined_on = re.search(r"Built on (\S+)", head).group(1)
else:
    joined_pages, joined_on = str(len(picked)), today
    with open(HERE + "research-pages-all-in-one.txt", "w", encoding="utf-8") as f:
        f.write("EVERY READING PAGE IN THE RESEARCH FOLDER IN ONE FILE\n")
        f.write("Built on " + today + " by the script named build-download-files.py. An AI chatbot (Claude) wrote the pages and no other person has rechecked the pages.\n")
        f.write("This file holds " + str(len(picked)) + " pages. Each page starts with a line of equals signs and then the path of the page and the direct download address of the page.\n")
        f.write("Large data files and program files are left out of this file and are listed at the end with a direct download address for each.\n\n")
        for x in picked:
            f.write("=" * 80 + "\nFILE: " + x["path"] + "\nDOWNLOAD: " + x["raw_url"] + "\n" + "=" * 80 + "\n\n")
            f.write(open(x["path"], encoding="utf-8", errors="ignore").read().rstrip() + "\n\n")
        f.write("=" * 80 + "\nFILES LEFT OUT OF THIS FILE (data files and program files and pictures)\n" + "=" * 80 + "\n\n")
        for x in left_out: f.write(x["path"] + " (" + str(x["bytes"]) + " bytes)\n" + x["raw_url"] + "\n\n")

# llms.txt : a short map for AI agents
with open(HERE + "llms.txt", "w", encoding="utf-8") as f:
    f.write("# spare-token-bug-fixes\n\n")
    f.write("> Research pages and reflections and free bug fixes that an AI chatbot (Claude) wrote for the repository author. Every file is public and may be downloaded for research. The repository author says anyone may use and copy and share the writing without asking. No other person has rechecked the pages.\n\n")
    f.write("## Download everything\n\n")
    f.write("- [Zip of the whole repository](" + ZIP + "): one download that holds every file\n")
    f.write("- [Every reading page in one text file](" + RAW + q(HERE + "research-pages-all-in-one.txt") + "): " + joined_pages + " pages joined into one plain text file on " + joined_on + " so pages added after that day are missing from the file\n")
    f.write("- [List of every file as JSON](" + RAW + q(HERE + "file-list.json") + "): path and title and size and direct download address for " + str(len(files)) + " files as of " + today + "\n")
    f.write("- [Live list of every file](" + LIVE + "): always current because GitHub builds the list at the moment of the request (put each path after the single file address below to download the file)\n")
    f.write("- [List of direct download addresses](" + RAW + q(HERE + "file-list.txt") + "): one address per line\n")
    f.write("- [Guide to nearly all the written text in Markdown parts](" + RAW + q(HERE + "everything-in-one.md") + "): lists the parts that join the reading pages and data files and public domain books for upload to a chatbot\n")
    f.write("- Any single file: " + RAW + "<path of the file>\n\n")
    f.write("## Folders with file counts as of " + today + "\n\n")
    counts = {}
    for x in files:
        bits = x["path"].split("/")
        if x["area"] == "top" or len(bits) < 3: continue
        depth = 3 if x["path"].startswith(RESEARCH + "ai-research-library/") and len(bits) > 3 else 2
        counts["/".join(bits[:depth])] = counts.get("/".join(bits[:depth]), 0) + 1
    known = {x["path"] for x in files}
    for folder in sorted(counts):
        guide = folder + "/README.md"
        target = RAW + q(guide) if guide in known else "https://github.com/" + OWNER_REPO + "/tree/main/" + q(folder)
        f.write("- [" + folder + "](" + target + "): " + str(counts[folder]) + " files\n")
    f.write("\n## Research pages\n\n")
    for x in files:
        if x["area"] == "research" and x["type"] == "md" and not gpt4o_bulk(x["path"]):
            f.write("- [" + x["title"] + "](" + x["raw_url"] + ")\n")
    f.write("\n## gpt-4o conversations\n\n- [Every gpt-4o conversation in one Markdown file](" + RAW + q(GPT4O + "one-file/gpt-4o-all-in-one.md") + "): about 76 MB with a reflection at the top and then every conversation in date order\n- [List of the separate conversation files](" + RAW + q(GPT4O + "conversations/README.md") + ")\n")
    f.write("\n## Other files\n\n- [Bug fix shelf map for AI agents](" + RAW + "boring-things/bug-fixes/llms.txt)\n- [Bug fix shelf list as JSON](" + RAW + "boring-things/bug-fixes/index.json)\n")

print("files listed", len(files), "| pages in all-in-one", len(picked), "| left out", len(left_out))
if LISTS_ONLY: sys.exit()

# everything-in-one.md and its parts : nearly all the written text of the repository in Markdown parts of under 40 MB each
BIBLE = RESEARCH + "bible-quote-builder/bible-source/"
DUPLICATE = RESEARCH + "emotion-stories/all-stories-in-one.md"
SOURCE = RESEARCH + "ai-research-library/source-texts/"
PART_LIMIT = 40_000_000  # bytes; GitHub warns about files over 50 MB so each part stays well under that size
def in_big(x):
    p, t = x["path"], x["type"]
    if p == DUPLICATE or p.startswith(BIBLE) or gpt4o_bulk(p): return False
    if x["area"] == "top": return t == "md"
    if x["area"] == "research": return t in ("md", "txt", "lean", "py")
    return t == "md"
order = {"top": 0, "research": 1, "boring-things": 2}
big = sorted((x for x in files if in_big(x)), key=lambda x: (order[x["area"]], x["path"]))
skipped = [x for x in files if not in_big(x)]
def chunk(items):
    parts, cur, size = [], [], 0
    for x in items:
        b = x["bytes"] + 400
        if cur and size + b > PART_LIMIT: parts.append(cur); cur, size = [], 0
        cur.append(x); size += b
    if cur: parts.append(cur)
    return parts
STORIES = SOURCE + "author-stories/"  # the author's own stories sit beside the books and count as writing so a reader who skips the book parts still gets the stories
def is_book(x): return x["path"].startswith(SOURCE) and not x["path"].startswith(STORIES)
writing = [x for x in big if not is_book(x)]
books = [x for x in big if is_book(x)]
groups = [("writing", p) for p in chunk(writing)] + [("books", p) for p in chunk(books)]
for old in glob.glob(HERE + "everything-in-one-part-*.md"): os.remove(old)
total = len(groups)
part_names = []
for i, (kind, items) in enumerate(groups, 1):
    name = HERE + "everything-in-one-part-" + str(i) + ".md"
    part_names.append((name, kind, items))
    with open(name, "w", encoding="utf-8") as f:
        f.write("# Everything in one file part " + str(i) + " of " + str(total) + "\n\n")
        if kind == "writing":
            f.write("This part joins " + str(len(items)) + " text files written for the repository at https://github.com/" + OWNER_REPO + " such as reading pages and reflections and plain text data files and Lean proof files and notes about each bug fix. ")
        else:
            f.write("This part joins " + str(len(items)) + " public domain books from the shared source texts folder of the AI research library so a chatbot can check every quote in the library against the whole book. ")
        f.write("The script named build-download-files.py built this part on " + today + " and the guide named everything-in-one.md in the same folder lists every part. An AI chatbot (Claude) wrote most of the pages and no other person has rechecked the pages.\n\n")
        f.write("Each joined file starts with a heading line that begins with the words FILE and then gives the path of the file so a reader or a chatbot can search for the path to jump to that file.\n\n")
        f.write("## List of the joined files in this part\n\n")
        for x in items: f.write("- " + x["path"] + "\n")
        for x in items:
            body = open(x["path"], encoding="utf-8", errors="ignore").read().rstrip()
            f.write("\n\n---\n\n# FILE: " + x["path"] + "\n\nDownload address: " + x["raw_url"] + "\n\n")
            if x["type"] == "md": f.write(body + "\n")
            else: f.write("````" + ("text" if x["type"] == "txt" else x["type"]) + "\n" + body + "\n````\n")
with open(HERE + "everything-in-one.md", "w", encoding="utf-8") as f:
    f.write("# Everything in one file\n\n")
    f.write("Nearly all the written text of the repository at https://github.com/" + OWNER_REPO + " is joined into " + str(total) + " Markdown parts so a person can upload one part or every part to a chatbot and ask questions about any topic in the repository. Each part stays under 40 megabytes because GitHub warns about files larger than 50 megabytes and many chatbots refuse very large uploads. The parts that hold the reading pages and reflections come first and the parts that hold the public domain books of the shared source texts folder come last so a person who wants only the writing can skip the book parts. The script named build-download-files.py built these files on " + today + ".\n\n")
    f.write("## The parts\n\n")
    for name, kind, items in part_names:
        what = "reading pages and reflections and data files" if kind == "writing" else "public domain books from the shared source texts folder"
        f.write("- [" + os.path.basename(name) + "](" + os.path.basename(name) + ") holds " + str(len(items)) + " files of " + what + " in about " + str(round(os.path.getsize(name) / 1_000_000, 1)) + " megabytes and has the direct download address " + RAW + q(name) + "\n")
    f.write("\n## Files left out of every part\n\n")
    f.write("The parts leave out videos and pictures and programs and patch files and the full text of the Bible (a public text that is easy to find elsewhere) and one page that only repeats the emotion stories. Every file left out is listed here with a direct download address.\n\n")
    for x in skipped:
        if not gpt4o_bulk(x["path"]): f.write("- " + x["path"] + " (" + str(x["bytes"]) + " bytes) " + x["raw_url"] + "\n")
    f.write("- The gpt-4o conversations folder (" + GPT4O + ") holds about 230 MB of conversation text and the reader program so the folder is left out here and every file there is listed in file-list.json\n")
    f.write("- The AI research library folder (" + LIBRARY + ") may grow to 100 MB of research pages written by an AI chatbot on its own so only the folder rules and index are joined here and the whole folder is joined in " + LIBRARY + "one-file/ai-research-library-all-in-one.md\n")
print("everything-in-one parts:", [(os.path.basename(n), len(i), os.path.getsize(n)) for n, k, i in part_names])
for n in sorted(GENERATED): print(n, os.path.getsize(n))

# ai-research-library-all-in-one.md : every page of the AI research library in one Markdown file, kept inside the library folder
LIB_ONE = LIBRARY + "one-file/ai-research-library-all-in-one.md"
os.makedirs(LIBRARY + "one-file", exist_ok=True)
first = ["README.md", "index.md", "discoveries-from-each-batch.md"]
pages = sorted(os.path.basename(p) for p in glob.glob(LIBRARY + "*.md") if os.path.basename(p) not in first + ["log.md"])
order = first + pages
with open(LIB_ONE, "w", encoding="utf-8") as f:
    f.write("# The AI research library in one file\n\n")
    f.write("This file joins every page of the AI research library at https://github.com/" + OWNER_REPO + "/tree/main/" + q(LIBRARY) + " into one Markdown file, so a person can read the whole library in one place or upload it to a chatbot. It opens with the library's rules, its index and its page of discoveries from each batch, then holds every reflection and research page in alphabetical order. The script named build-download-files.py rebuilt this file on " + today + " and rebuilds it every time the repository's download files are rebuilt. An AI chatbot (Claude) wrote the pages. The public domain book texts in the source-texts folder are left out, since each page links to its source.\n\n")
    f.write("## Pages in this file\n\n")
    for n in order: f.write("- " + n + "\n")
    for n in order:
        body = open(LIBRARY + n, encoding="utf-8", errors="ignore").read().rstrip()
        f.write("\n\n---\n\n# FILE: " + LIBRARY + n + "\n\n" + body + "\n")
print(LIB_ONE, os.path.getsize(LIB_ONE))
