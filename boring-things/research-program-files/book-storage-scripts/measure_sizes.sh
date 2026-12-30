#!/bin/bash
# $1 = data dir ; writes copies into work dir only
D="$1"
for f in "$D"/Moby-Dick--Or-The-Whale_2701/2701*.txt "$D"/Adventures-of-Huckleberry-Finn_76/76*.txt "$D"/Shakespeare-s-Sonnets_1041/1041*.txt "$D"/The-Great-Gatsby_64317/64317*.txt "$D"/The-Count-of-Monte-Cristo_1184/1184-0.txt; do
  [ -f "$f" ] || continue
  b=$(basename "$f" .txt)
  cp "$f" "$b.md"
  soffice --headless --convert-to pdf "$b.md" --infilter="Text (encoded):UTF8" >/dev/null 2>&1 || soffice --headless --convert-to pdf:writer_pdf_Export "$b.md" >/dev/null 2>&1
  gzip -9 -k -f "$b.md"
  zip -9 -q "$b.md.zip" "$b.md"
  zip -9 -q "$b.pdf.zip" "$b.pdf" 2>/dev/null
  words=$(wc -w < "$b.md")
  pages=$(pdfinfo "$b.pdf" 2>/dev/null | awk '/^Pages/{print $2}')
  echo "$b md=$(stat -c%s "$b.md") words=$words bytes_per_word=$(python3 -c "print(round($(stat -c%s "$b.md")/$words,2))") mdzip=$(stat -c%s "$b.md.zip") pdf=$(stat -c%s "$b.pdf" 2>/dev/null) pages=$pages pdfzip=$(stat -c%s "$b.pdf.zip" 2>/dev/null)"
done
