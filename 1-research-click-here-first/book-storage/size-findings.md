# How much space the free public domain library needs

> **About this page:** One AI model (Claude) wrote this page on 5 December 2026 after the author of this repository asked whether storing the Project Gutenberg books as markdown instead of PDF files would save space and how much storage the whole library would need. The author also asked how common it is to keep papers and books on GitHub where anyone can download everything within a minute or two. The size measurements were made with the script measure_sizes.sh in the folder boring-things/research-program-files/book-storage-scripts with the printed results beside it and the other numbers were taken from the sources linked at the bottom. No other person has reviewed the page.

## The short answer

Markdown takes about a fifth of the space of a plain PDF and about a twelfth once the markdown is zipped. The whole Gutenberg library of 79737 books would fit in roughly 11 to 12 GB zipped which is small enough for a cheap flash drive or a phone.

## What was measured

Five public domain books were downloaded from GitHub and each got a markdown copy and a plain typeset PDF with no pictures.

- **Moby Dick:** 1.3 MB as markdown and 0.5 MB zipped and 5.0 MB as a PDF.
- **Huckleberry Finn:** 0.6 MB as markdown and 0.2 MB zipped and 2.8 MB as a PDF.
- **The Great Gatsby:** 0.3 MB as markdown and 0.1 MB zipped and 1.4 MB as a PDF.
- **Shakespeare's Sonnets:** 0.12 MB as markdown and 0.05 MB zipped and 0.64 MB as a PDF.
- **The Count of Monte Cristo:** 2.8 MB as markdown and 1.0 MB zipped and 13.3 MB as a PDF.
- **The pattern:** across the five books the PDF was 3.9 to 5.2 times bigger than the markdown and zipping shrank the markdown to about 38% of its size. The words averaged 5.3 to 6.0 bytes each (letters plus the space and punctuation around each word).
- **What the plain PDFs leave out:** PDFs with illustrations or scanned page images would be much bigger and those were not measured.

## The whole library estimated

- **Average book size:** a Gutenberg collection of older books used for training language models averaged about 399 KB of plain text per book.
- **The total:** 79737 books times about 350 to 400 KB gives roughly 28 to 32 GB as markdown and 11 to 12 GB zipped and about 130 to 150 GB as plain PDFs. Markdown therefore saves roughly 4 of every 5 bytes compared with PDF.
- **Gutenberg already has a small version:** Gutenberg offers each book as plain text and HTML and EPUB and Kindle files. The plain text is almost exactly the size of markdown so the saving is against PDF and not against the Gutenberg plain text files.
- **Pictures are the real space hog:** the GitHub copy of The Count of Monte Cristo took 1.1 GB on disk while the text was only 2.8 MB because the folder holds the scanned illustrations of the book. A full Gutenberg mirror with every format and picture runs to hundreds of GB for that reason.

## Keeping papers and books where anyone can download everything

- **GitHub downloads are one click:** the green Code button on any public repository has a Download ZIP option that packs every file into one file with no account and no fee.
- **GitHub keeps collections small:** GitHub blocks single files larger than 100 MB and recommends keeping a repository under 1 GB (strongly under 5 GB). Text collections fit easily while a whole library with pictures does not.
- **Every Gutenberg book in its own repository:** a volunteer project called GITenberg loaded almost 57000 Gutenberg texts into GitHub with one repository per book (and rebuilt EPUB and PDF and Kindle files for nearly all of them). One repository per book keeps each repository small but grabbing the whole library then takes a script instead of one button.
- **Polished editions on GitHub:** a volunteer project called Standard Ebooks keeps the source of each of its carefully formatted public domain editions on GitHub and dedicates its own formatting work to the public domain.
- **Gutenberg invites full copies:** Gutenberg welcomes anyone setting up a full copy of the collection with a syncing tool called rsync and asks automated downloaders to pause between files.
- **The arXiv paper server works the other way:** a single arXiv paper is free to read but the complete set of arXiv PDFs is offered through cloud storage where the downloader pays the bandwidth bill. One estimate put the full PDF download at about 1.1 TB and about 100 dollars.
- **GitHub beside papers:** in 2021 one in five arXiv papers linked to GitHub and those repositories mostly hold code and data and the files needed to repeat an experiment while the paper itself stays on arXiv or in a journal.
- **Copyright differs by country:** the Gutenberg and Standard Ebooks texts are public domain in the United States and copyright terms differ in other countries.

## Sources

- [Gutenberg book count](https://www.gutenberg.org/)
- [The Gutenberg collection inside a training dataset](https://github.com/EleutherAI/the-pile)
- [GitHub file size limits](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github)
- [GITenberg launch report](https://infodocket.com/2018/10/30/a-new-resource-for-public-domain-e-books-gitenberg-prototype-officially-launches)
- [Standard Ebooks on GitHub](https://standardebooks.org/about/what-makes-standard-ebooks-different)
- [Gutenberg mirroring guide](https://gutenberg.org/help/mirroring.html)
- [arXiv bulk download](https://info.arxiv.org/help/bulk_data_s3.html)
- [Size and cost of the full arXiv download](https://github.com/mattbierbaum/arxiv-public-datasets)
- [GitHub links in arXiv papers](https://arxiv.org/abs/2208.04895)
