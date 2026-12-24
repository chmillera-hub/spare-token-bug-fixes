# Every reading page in parts that are small enough to open:

These plain text files hold every reading page in the research folder joined end to end so that a person or a chatbot can download all of the writing in a few pieces. There's one big file like it in another folder and that one's getting close to the size that GitHub will refuse so these are cut into parts of about 20 million letters each.

Each page starts with a line of equals signs and then says which file it was. The pages were written by AI chatbots and nobody checks each one before it goes up. The gpt-4o chat logs aren't in here because they're about 230 million letters all by themselves.

## The parts:

- [part-01.txt](part-01.txt) has 1798 pages and it's about 19.9 million letters long. It goes from `1-research-click-here-first/README.md` to `ai-research-library/astra-6.3`.
- [part-02.txt](part-02.txt) has 1136 pages and it's about 20.0 million letters long. It goes from `ai-research-library/astra-6.3` to `ai-research-library/opus-5.5`.
- [part-03.txt](part-03.txt) has 360 pages and it's about 8.7 million letters long. It goes from `ai-research-library/opus-5.5` to `ai-research-library/opus-5.5`.
- [part-04.txt](part-04.txt) has 19 pages and it's about 20.0 million letters long. It goes from `ai-research-library/opus-5.5` to `ai-research-library/opus-5.5`.
- [part-05.txt](part-05.txt) has 1721 pages and it's about 20.0 million letters long. It goes from `ai-research-library/opus-5.5` to `ai-research-library/opus-5.6`.
- [part-06.txt](part-06.txt) has 1957 pages and it's about 20.0 million letters long. It goes from `ai-research-library/opus-5.6` to `spiritual-reflections/jesus-loves-you-phrase.md`.
- [part-07.txt](part-07.txt) has 119 pages and it's about 0.9 million letters long. It goes from `spiritual-reflections/love-enemies-protect-yourself.md` to `zeta-sums/zeta3-golden.md`.

## How it's made:

- [The small program](build-parts.py) that joins the pages. It only writes in this folder.
