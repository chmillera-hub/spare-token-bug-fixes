# Rebuilds the download helper files in this folder.
# Run from the top folder of the repository:  python3 boring-things/download-everything/build-download-files.py
# The script reads the list of tracked files from git and writes four files next to this script:
#   file-list.json  file-list.txt  research-pages-all-in-one.txt  llms.txt
# and one more file named everything-in-one.md which joins nearly all the written text of the repository for upload to a chatbot.
import subprocess, json, os, datetime, urllib.parse

OWNER_REPO = "chmillera-hub/spare-token-bug-fixes"
RAW = "https://raw.githubusercontent.com/" + OWNER_REPO + "/main/"
BLOB = "https://github.com/" + OWNER_REPO + "/blob/main/"
SITE = "https://chmillera-hub.github.io/spare-token-bug-fixes/"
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

paths = sorted(p for p in subprocess.run(["git", "-c", "core.quotePath=false", "ls-files"], capture_output=True, text=True).stdout.split("\n") if p and p not in GENERATED)
today = datetime.date.today().isoformat()
files = []
for p in paths:
    ext = p.rsplit(".", 1)[-1].lower() if "." in os.path.basename(p) else ""
    files.append({"path": p, "title": title_of(p), "bytes": os.path.getsize(p), "type": ext,
                  "area": "research" if p.startswith(RESEARCH) else ("boring-things" if p.startswith("boring-things/") else "top"),
                  "raw_url": RAW + q(p), "page_url": BLOB + q(p)})

json.dump({"repository": "https://github.com/" + OWNER_REPO, "website": SITE, "zip_of_everything": ZIP,
           "raw_url_pattern": RAW + "<path>", "built_on": today, "file_count": len(files),
           "total_bytes": sum(f["bytes"] for f in files), "files": files},
          open(HERE + "file-list.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)

with open(HERE + "file-list.txt", "w", encoding="utf-8") as f:
    for x in files: f.write(x["raw_url"] + "\n")

# One text file that holds every reading page in the research folder
picked = [x for x in files if x["area"] == "research" and not gpt4o_bulk(x["path"]) and (x["type"] == "md" or (x["type"] == "txt" and x["bytes"] <= SMALL_TEXT_LIMIT))]
left_out = [x for x in files if x["area"] == "research" and x not in picked and not gpt4o_bulk(x["path"])]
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
    f.write("- [Every reading page in one text file](" + RAW + q(HERE + "research-pages-all-in-one.txt") + "): " + str(len(picked)) + " pages joined into one plain text file\n")
    f.write("- [List of every file as JSON](" + RAW + q(HERE + "file-list.json") + "): path and title and size and direct download address for " + str(len(files)) + " files\n")
    f.write("- [List of direct download addresses](" + RAW + q(HERE + "file-list.txt") + "): one address per line\n")
    f.write("- Any single file: " + RAW + "<path of the file>\n\n")
    f.write("## Research pages\n\n")
    for x in files:
        if x["area"] == "research" and x["type"] == "md" and not gpt4o_bulk(x["path"]):
            f.write("- [" + x["title"] + "](" + x["raw_url"] + ")\n")
    f.write("\n## gpt-4o conversations\n\n- [Every gpt-4o conversation in one Markdown file](" + RAW + q(GPT4O + "one-file/gpt-4o-all-in-one.md") + "): about 76 MB with a reflection at the top and then every conversation in date order\n- [List of the separate conversation files](" + RAW + q(GPT4O + "conversations/README.md") + ")\n")
    f.write("\n## Other files\n\n- [Bug fix shelf map for AI agents](" + RAW + "boring-things/bug-fixes/llms.txt)\n- [Bug fix shelf list as JSON](" + RAW + "boring-things/bug-fixes/index.json)\n")

print("files listed", len(files), "| pages in all-in-one", len(picked), "| left out", len(left_out))

# everything-in-one.md : one large Markdown file with nearly all the written text of the repository
BIBLE = RESEARCH + "bible-quote-builder/bible-source/"
DUPLICATE = RESEARCH + "emotion-stories/all-stories-in-one.md"
def in_big(x):
    p, t = x["path"], x["type"]
    if p == DUPLICATE or p.startswith(BIBLE) or gpt4o_bulk(p): return False
    if x["area"] == "top": return t == "md"
    if x["area"] == "research": return t in ("md", "txt", "lean", "py")
    return t == "md"
order = {"top": 0, "research": 1, "boring-things": 2}
big = sorted((x for x in files if in_big(x)), key=lambda x: (order[x["area"]], x["path"]))
skipped = [x for x in files if not in_big(x)]
with open(HERE + "everything-in-one.md", "w", encoding="utf-8") as f:
    f.write("# Everything in one file\n\n")
    f.write("This file joins " + str(len(big)) + " text files from the repository at https://github.com/" + OWNER_REPO + " into one Markdown file so that a person can upload a single file to a chatbot and ask questions about any topic in the repository. The script named build-download-files.py built this file on " + today + ". An AI chatbot (Claude) wrote most of the pages and no other person has rechecked the pages.\n\n")
    f.write("Each joined file starts with a heading line that begins with the words FILE and then gives the path of the file. A reader or a chatbot can search this file for the path of a file to jump to that file.\n\n")
    f.write("This file holds the reading pages and the plain text data files of the research folder and the Lean proof files and the notes about each bug fix. This file leaves out videos and pictures and programs and patch files and the full text of the Bible (a public text that is easy to find elsewhere) and one page that only repeats the emotion stories. The end of this file lists every file that was left out with a direct download address.\n\n")
    f.write("## List of the joined files\n\n")
    for x in big: f.write("- " + x["path"] + "\n")
    for x in big:
        body = open(x["path"], encoding="utf-8", errors="ignore").read().rstrip()
        f.write("\n\n---\n\n# FILE: " + x["path"] + "\n\nDownload address: " + x["raw_url"] + "\n\n")
        if x["type"] == "md": f.write(body + "\n")
        else: f.write("````" + ("text" if x["type"] == "txt" else x["type"]) + "\n" + body + "\n````\n")
    f.write("\n\n---\n\n# FILES LEFT OUT OF THIS FILE\n\n")
    for x in skipped:
        if not gpt4o_bulk(x["path"]): f.write("- " + x["path"] + " (" + str(x["bytes"]) + " bytes) " + x["raw_url"] + "\n")
    f.write("- The gpt-4o conversations folder (" + GPT4O + ") holds about 230 MB of conversation text and the reader program so the folder is left out here and every file there is listed in file-list.json\n")
    f.write("- The AI research library folder (" + LIBRARY + ") may grow to 100 MB of research pages written by an AI chatbot on its own so only the folder rules and index are joined here and every page there is listed in file-list.json\n")
print("everything-in-one.md holds", len(big), "files |", os.path.getsize(HERE + "everything-in-one.md"), "bytes")
for n in sorted(GENERATED): print(n, os.path.getsize(n))

# ai-research-library-all-in-one.md : every page of the AI research library in one Markdown file, kept inside the library folder
import glob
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
