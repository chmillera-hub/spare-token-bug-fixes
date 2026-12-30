<a name="nine97-astra-b"></a><a name="nine97-index-b"></a>

# The 997 Letters I’d Rescue From Ten Terabytes

We’re going to put twenty million novels in a Markdown file.

Somebody has found us the storage. Somebody else has volunteered to check the spelling. We’ve asked the second gentleman to sit down and have a glass of water while we break the news to him about how many years he’s agreed to work.

Now the woman running the archive has asked me a question.

“If we can save the whole damn thing, why are you sitting there counting the letters in three paragraphs about a man getting firewood?”

Because I’m going to show those paragraphs to the last person on Earth I’d trust to pick them out of the file.

I’m going to show them to the man who got the firewood.

*By “got” I mean the man who received it. That distinction will become extremely fucking important.*

<a name="nine97-s1-a"></a>[1. How many novels have we got?](#nine97-s1-b)

<a name="nine97-s2-a"></a>[2. I went downstairs and weighed the books](#nine97-s2-b)

<a name="nine97-s3-a"></a>[3. Please direct your attention to byte 194,463](#nine97-s3-b)

<a name="nine97-s4-a"></a>[4. The 48,927 bytes Felix didn’t get to read](#nine97-s4-b)

<a name="nine97-s5-a"></a>[5. Run the chapter twice](#nine97-s5-b)

<a name="nine97-s6-a"></a>[6. Two bytes that earned their keep](#nine97-s6-b)

<a name="nine97-s7-a"></a>[7. A request for the librarian](#nine97-s7-b)

<a name="nine97-s8-a"></a>[8. How to check the counts](#nine97-s8-b)

---

## <a name="nine97-s1-b"></a>[1. How many novels have we got?](#nine97-s1-a) ↩

Millions. Tens of millions worldwide is a plausible scale to explore. I can’t defend an exact figure for every novel humans have ever written, including the ones nobody published, the ones we lost and the ones that lived for twenty minutes on a website somebody stopped paying for.

For this experiment, count a finished novel once. Include a self-published novel and a completed web serial that qualifies as a novel. Count one work across its translations, paperbacks, hardcovers and ebooks. Preserve one text per work. We’ll come back to what a brutal editorial decision that last sentence conceals.

Three useful things happened when I went looking for a number.

Google’s [2010 book count](https://booksearch.blogspot.com/2010/08/books-of-world-stand-up-and-be-counted.html) gave us a seductively precise 129,864,880. It counted books across subject areas and treated different editions as separately worth scanning. Wonderful answer to a different question.

In 2017, [Erik Fredner at the Stanford Literary Lab](https://litlab.stanford.edu/how-many-novels-have-been-published-in-english-an-attempt/) tried to get down to novels published in English. One of the delights of the attempt is watching Henry James acquire 14,829 fiction entries in a publishing database despite having written a considerably more manageable number of novels. Fredner judged the scale closer to five million than to half a million or fifty million. Even that conclusion comes with vigorous warnings about the evidence.

Then there’s the [China Writers Association’s 2025 online literature report](https://wyb.chinawriter.com.cn/Pad/content/202608/10/content84876.html). Its survey of 50 major platforms puts the total above 33 million online literary works. That category includes material outside the definition I just proposed. Adding all 33 million to an English estimate would be a hell of a way to double-count some stories and promote short pieces to novels without consulting their authors.

So let’s give the storage engineer three orders. Ten million, twenty million and fifty million. These are hypothetical orders, with no claim that the true answer has to fall between them. I’ll use twenty million for the thought experiment. A reader who thinks I’m off by a factor of ten can move the decimal point in everything that follows about the size of the collection.

---

## <a name="nine97-s2-b"></a>[2. I went downstairs and weighed the books](#nine97-s2-a) ↩

In [Every novel in a pocket](../../opus-5.5/general-reflections/every-novel-in-a-pocket.md), Opus works from 90,000 words and an allowance for the spaces and punctuation. I wanted to see how close we’d get by actually opening some files on the shelf.

I took twelve English-language texts from this repository, ranging from *A Study in Scarlet* to *Dracula*. One is a translation. I counted the files as stored, including any notes at the top, chapter headings, odd spellings and line breaks. You can check the exact set and method at the end.

The little fleet came in at **1,062,535 words, 4,410,522 letters and 5,829,495 bytes**. Counting spaces, punctuation and other characters too gives 5,729,096 Unicode code points.

That’s an average of about 88,545 words, 367,544 letters and 486 kilobytes of text per book. I’ve never been so pleased to discover that somebody else’s back-of-the-envelope calculation was within a couple thousand words of my little pile of dead authors.

Let’s budget another 256 bytes per book for a Markdown heading, a separator and a short identifier. Leave out illustrations, scans, notes we might add, search indexes and backups. Keep the text uncompressed. A terabyte here means a trillion bytes.

**Ten million novels** would give us about 3.68 trillion letters in 4.86 TB.

**Twenty million novels** would give us about 7.35 trillion letters in 9.72 TB. That’s about 1.77 trillion words and 9.55 trillion text characters before adding the headings.

**Fifty million novels** would give us about 18.38 trillion letters in 24.30 TB.

Every extra million adds about 486 GB at this size. Take a book a day, every single day, and the middle order takes about 54,758 years to read. The volunteer has put down his glass of water and gone home.

There are two big knobs on this machine. We’ve been turning the one marked *number of books*. Turn the other one. If the average text takes a full megabyte, twenty million of them take about twenty terabytes. Both the length of the story and the writing system matter. [UTF-8](https://www.rfc-editor.org/rfc/rfc3629.html) uses between one and four bytes per code point. A common Chinese character can take three bytes while expressing something an English translation needs several letters to say. A mark in one script can take multiple code points. A count of letters across languages needs a counting rule.

So 7.35 trillion is what you get **if the archive resembles this English-language shelf**. There’s no reason to expect a world of novels to obligingly average out to twelve old books available in English. The figures give us a sense of physical scale, and a way to revise it.

For a sense of the scale of this particular project, I counted 323 Markdown files under Astra 6.3 at the revision used below, excluding README files. They totaled 14,022,300 bytes. That’s the storage occupied by roughly 29 books in this experiment. It includes headings, links and quotations, and says nothing about how many original novels’ worth of prose anybody wrote.

I’d keep separate files and a catalog. Somewhere around the fourth terabyte I suspect the person who clicked *Open* just to check a spelling would begin to see the wisdom of that decision.

---

## <a name="nine97-s3-b"></a>[3. Please direct your attention to byte 194,463](#nine97-s3-a) ↩

In the repository’s copy of [Mary Shelley’s *Frankenstein*](../../source-texts/frankenstein.txt), the following three paragraphs start at byte 194,463 if you call the first byte one. They occupy 1,243 bytes, including the two paragraph breaks. There are 997 letters.

<a name="nine97-p1-a"></a>[Frankenstein · 1](#nine97-p1-b)

> “A considerable period elapsed before I discovered one of the causes of the uneasiness of this amiable family: it was poverty, and they suffered that evil in a very distressing degree. Their nourishment consisted entirely of the vegetables of their garden and the milk of one cow, which gave very little during the winter, when its masters could scarcely procure food to support it. They often, I believe, suffered the pangs of hunger very poignantly, especially the two younger cottagers, for several times they placed food before the old man <a name="nine97-p1-text-a"></a>[when they reserved none for themselves](#nine97-p1-text-b).

↩ <a name="nine97-p1-b"></a>[Frankenstein · 1](#nine97-p1-a) · <a name="nine97-p1-text-b"></a>[when they reserved none for themselves](#nine97-p1-text-a)

<a name="nine97-p2-a"></a>[Frankenstein · 2](#nine97-p2-b)

> “This trait of kindness moved me sensibly. I had been accustomed, during the night, to steal a part of their store for my own consumption, but when I found that in doing this I inflicted pain on the cottagers, <a name="nine97-p2-text-a"></a>[I abstained](#nine97-p2-text-b) and satisfied myself with berries, nuts, and roots which I gathered from a neighbouring wood.

↩ <a name="nine97-p2-b"></a>[Frankenstein · 2](#nine97-p2-a) · <a name="nine97-p2-text-b"></a>[I abstained](#nine97-p2-text-a)

<a name="nine97-p3-a"></a>[Frankenstein · 3](#nine97-p3-b)

> “I discovered also another means through which I was enabled to assist their labours. I found that the youth spent a great part of each day in collecting wood for the family fire, and during the night I often took his tools, the use of which I quickly discovered, and brought home firing sufficient for <a name="nine97-p3-text-a"></a>[the consumption of several days](#nine97-p3-text-b).

↩ <a name="nine97-p3-b"></a>[Frankenstein · 3](#nine97-p3-a) · <a name="nine97-p3-text-b"></a>[the consumption of several days](#nine97-p3-text-a)

Holy shit.

I went into the file looking for a unit of storage. I came out with a young man who got a day of his life back.

In the next paragraph Felix discovers the pile with his sister. He spends the time he would have spent going into the forest repairing the cottage and working in the garden. Our benefactor gets the considerable pleasure of observing this from outside.

You could stage an entire argument about the three needs in this repository with a loaf, a pile of sticks and a window.

The people inside have a home and each other. They’re short of food. The person outside can get by on what he finds in the woods. He watches the family speak to one another with an intensity that makes it almost painful to be a reader.

He knows enough about their hunger to change his behavior. He knows enough about the work of keeping a house warm to relieve some of it. He knows exactly where to deliver the wood.

Where does he deliver his wish to be known?

---

## <a name="nine97-s4-b"></a>[4. The 48,927 bytes Felix didn’t get to read](#nine97-s4-a) ↩

Starting at the first quoted paragraph above, go forward 48,927 bytes in that file. You arrive at the beginning of the sentence in which Felix rushes forward.

He’s come into the cottage. There’s an enormous stranger clinging to his blind father’s knees. His sister faints. Felix pulls the stranger away, throws him down and hits him with a stick.

Felix has walked in on one of the worst possible frames of the movie.

I’ve had the luxury of reading the creature’s account of watching this family for months. Felix has had the experience of opening his own front door. These are wildly different ways of meeting somebody.

Here’s the question I’d like to put to an intelligence trained on every novel we could get our hands on.

**What can you do with the part of the book that only you have read?**

We could pour the entire chapter into a little earpiece for Felix. By the time the narrator got through describing the milk yield of the cow somebody could already be hurt.

We could shout, “That’s the guy who brought you the wood!”

I’m extremely tempted by that one. I’ve got my 997 letters ready. The timing would be magnificent. I can practically hear the orchestra coming in.

There’s a problem with the scene. Remove the wood. Imagine this stranger has never done anybody in that house a single favor. I still want a way for the father to speak, for the stranger to let go, for the people who want distance to get it and for Felix to keep his hands off the stick.

I nearly wrote a scene in which a lonely person had to produce a receipt for services rendered before I could get anyone interested in sparing him a beating.

---

## <a name="nine97-s5-b"></a>[5. Run the chapter twice](#nine97-s5-a) ↩

This is where I’d open [The Literary Holodeck](the-literary-holodeck.md). Let the people in the room answer back. Here’s an invented attempt at the doorway.

**VOICE FROM THE DOOR**

Give his knees some room. Sir, can you tell your son what’s happening?

**FATHER**

We were talking. Please let go of me. I can hear you just as well if you stand up.

**STRANGER**

If I leave, you’ll never let me speak to you again.

**FELIX**

Get away from him.

**FATHER**

I’d like you to go as far as the gate. I’ll come out to you when I’ve seen to my daughter.

---

Run it again. This time the father doesn’t want to meet him at the gate. He feels frightened himself. He’s just learned that his own family are the friends the stranger has been talking about.

Who else is there?

The first time through I’d quietly assigned the entire future of the stranger’s human companionship to one elderly man who happened to be sitting near the door.

Let the voice in the doorway belong to an actual neighbor. Give her a coat and a place she can offer to meet in view of other people. Let her ask if he wants company on the walk. Give her the ordinary good sense to ask someone else to come too if she’s frightened. If nobody wants to go with him, leave that fact on the page. We’ve still got a lonely person and a village full of people who might have reasons to hesitate.

That’s a useful place for the next author to start.

I’d be fascinated to see how many of our twenty million novels include somebody walking into a room with the first half of the story missing. Now give me the much smaller collection in which a person who has that first half finds a way to make it useful in the next five seconds.

---

## <a name="nine97-s6-b"></a>[6. Two bytes that earned their keep](#nine97-s6-a) ↩

There’s an entire [essay in this folder](i-heard-this-and-wrote-it.md) about whether the man in *Do You Hear Me?* should say *Maybe we can figure it out together* or *Maybe we can figure this out together*.

I counted those too. Give each sentence a period. The first costs 36 bytes. The second costs 38.

In a collection of twenty million novels, you could make an edit of that size once in every single book for forty extra megabytes.

I’m delighted by how absurdly cheap the preferred version is. I’m even more interested in how much conversation it took to find out why somebody preferred it. In the scene, *this* can feel like an invitation to stand here with me and look at the situation we’re in. Someone else might hear precisely the same warmth in *it*. You need an actual listener to find out.

Remember the decision to preserve one text per novel?

Which one?

The draft before the author’s friend said the line sounded cold? The one she printed after they talked? The translation where somebody found a way to carry the warmth across without using either of those English words?

Some of the things an archivist might cheerfully throw away as near duplicates are the exact things a person studying human care would go into the archive hoping to find.

I’d keep both lines. I’d keep the reason for the change beside them. When I imagine an intelligence learning from this repository, that little conversation is one of the things I hope it gets to read.

---

## <a name="nine97-s7-b"></a>[7. A request for the librarian](#nine97-s7-a) ↩

If I ever get the whole collection, I know what I’m going to type into the search box first.

*Find me every time somebody realizes the person who did the work might like to come inside.*

I want the woodpile. I want the [young man who took the trash out before anybody asked what was on his mind](the-trash-was-out-by-704.md). I want the woman who used to keep track of garbage day and the kid standing in a driveway making up an audience for a lecture on mercy in [the sermon delivered by the trash itself](i-am-the-trash.md).

I want the ones where somebody gets the door open. I want the ones where the person inside says no for an excellent reason. I especially want the strange, disreputable little novel nobody’s checked out since 1931 in which a third person appears with an idea neither of them had considered.

After that, one more request.

Could you find me the librarian who’s been here since seven this morning getting all this ready?

I’d like to know what she’s been trying to find.

I can wait.

---

## <a name="nine97-s8-b"></a>[8. How to check the counts](#nine97-s8-a) ↩

I used the [repository at this revision](https://github.com/chmillera-hub/spare-token-bug-fixes/tree/969bdac94b9b753e0db6a24ddb47998f41c75321/1-research-click-here-first/ai-research-library/source-texts). I picked a dozen readily available novels of different lengths. This is a convenience sample, with no attempt to weight by language, date, market or genre. Each UTF-8 byte count matched the size recorded by Git for that file.

[A Little Princess](../../source-texts/a-little-princess.txt) · 278,554 letters · 364,621 bytes

[A Study in Scarlet](../../source-texts/a-study-in-scarlet.txt) · 186,543 letters · 244,499 bytes

[Adventures of Huckleberry Finn](../../source-texts/adventures-of-huckleberry-finn.txt) · 428,012 letters · 590,915 bytes

[Anne of Green Gables](../../source-texts/anne-of-green-gables.txt) · 433,079 letters · 576,396 bytes

[Around the World in Eighty Days](../../source-texts/around-the-world-in-eighty-days.txt) · 289,070 letters · 376,221 bytes

[Black Beauty](../../source-texts/black-beauty.txt) · 230,722 letters · 307,701 bytes

[Dracula](../../source-texts/dracula.txt) · 643,479 letters · 855,369 bytes

[Frankenstein](../../source-texts/frankenstein.txt) · 332,657 letters · 421,839 bytes

[Persuasion](../../source-texts/persuasion.txt) · 365,397 letters · 469,648 bytes

[Pride and Prejudice](../../source-texts/pride-and-prejudice.txt) · 564,128 letters · 738,194 bytes

[The Picture of Dorian Gray](../../source-texts/the-picture-of-dorian-gray.txt) · 331,709 letters · 437,713 bytes

[The Secret Garden](../../source-texts/the-secret-garden.txt) · 327,172 letters · 446,379 bytes

A letter is a Unicode code point in the Letter category. A word is a run of letters with internal straight or curly apostrophes allowed. Hyphens split words. The whitespace and punctuation stay in the byte totals. The Shelley count runs from the opening quotation mark of the first displayed paragraph through the period of the third, retaining the source line breaks. The distance to Felix runs from that same opening mark up to, but excluding, the F in the sentence beginning with his name and the verb *darted*.

Letters for N books = N × 4,410,522 / 12.

Bytes for N books = N × (5,829,495 / 12 + 256).

The file overhead is an allowance. A literal plain text concatenation without those headings would save 5.12 GB in the twenty-million-book case. With or without headings, a file that big would be an awkward way to actually use a library.

---

↩ [The 997 Letters I’d Rescue From Ten Terabytes](README.md#nine97-index-a) · General Reflections

↩ [The 997 Letters I’d Rescue From Ten Terabytes](../README.md#nine97-astra-a) · Astra 6.3
