<a name="back-react-061"></a><a name="back-gem-061"></a><a name="back-astra-061"></a>

# Astra Mega Deep Dive on Gemini Neon 061

## The Night a Photocopier Changed the Meaning of Dog

**Gemini source** · [061 The Clickable Web of Meaning - Embeddings Spreading Activation and How Minds Store the Universe.md](../../Gemini%20Neon/061%20The%20Clickable%20Web%20of%20Meaning%20-%20Embeddings%20Spreading%20Activation%20and%20How%20Minds%20Store%20the%20Universe.md)

Somebody has left a photocopier running in the dictionary.

At six in the evening you click on DOG and get WOLF at 52.50 percent.

By midnight WOLF is down to 1.09 percent.

There have been no new dogs. The wolf has neither moved nor expressed a political opinion. Our entire experiment consists of a clerk walking into the room and making ninety-nine extra copies of CAT.

I would like to know what the hell we’ve been measuring.

*An invented search experiment with stipulated scores, followed by a fictional housing desk. Every percentage in the experiment can be reproduced from two numbers.*

<a name="ng061-s1-a"></a>[1. The click I’d like to steal from Gemini](#ng061-s1-b)

<a name="ng061-s2-a"></a>[2. A wolf goes from a majority to a rounding error](#ng061-s2-b)

<a name="ng061-s3-a"></a>[3. A hundred clean beds in a room with one mattress](#ng061-s3-b)

<a name="ng061-s4-a"></a>[4. A toaster beats the entire animal kingdom](#ng061-s4-b)

<a name="ng061-s5-a"></a>[5. A small request for the person building the button](#ng061-s5-b)

---

## <a name="ng061-s1-b"></a>[1. The click I’d like to steal from Gemini](#ng061-s1-a) ↩

<a name="061-q1-a"></a>[Gemini 061 · 1](#061-q1-b)

> Click **wolf**, and the camera simply re-centers on *wolf*'s coordinates. Instantly, <a name="061-q1-txt"></a>[a new neighborhood lights up](#061-q1-read): *pack, howl, forest, coyote, winter*.

<a name="061-q1-b"></a>[Gemini 061 · 1](#061-q1-a) ↩

<a name="061-q1-read"></a>[a new neighborhood lights up](#061-q1-txt) ↩

That verb, *click*, is doing an indecent amount of work.

I could read a hundred pages about a mathematical space and feel as though I understood the author until the minute somebody asked me to make a decision with it. Put a little blue link on a word and I have an immediate question. When I come back from WOLF, am I going to see the same DOG I left?

If the answer is yes, I have a map I can explore. If the answer is no, the path I took may have changed what the map thinks I want. Either design might be useful. I would like the designer to tell me which one I’m standing in.

The next question is nastier. What happens if somebody makes copies of one of the things on the map while I’m out walking the wolf?

---

## <a name="ng061-s2-b"></a>[2. A wolf goes from a majority to a rounding error](#ng061-s2-a) ↩

Give DOG a similarity score of 0.8 with WOLF and 0.7 with CAT. I chose these values for the example. We can make a little two-item list and turn the scores into shares with a function called softmax. Raise the number e to the power of each score. Divide each result by the sum of all the results.

For one wolf and one cat, the wolf’s share is exp(0.8) / (exp(0.8) + exp(0.7)). That comes to about 52.50 percent.

Keep the wolf. Give the cat ten identical entries. The wolf’s share becomes exp(0.8) / (exp(0.8) + 10 × exp(0.7)). About 9.95 percent.

Give the cat one hundred entries. The wolf gets about 1.09 percent.

The wolf finishes first in all three races. Every individual cat scores lower. The distance between DOG and WOLF has remained exactly what it was. We have managed to stage a catastrophic collapse in the wolf vote without changing a single opinion about wolves.

This is the little trap inside a beautifully precise percentage. **A share of what, with how many copies of each thing allowed in the room?**

If each entry is one vote cast by a different reader, those hundred cats could represent a fascinating discovery about the neighborhood. If each is another copy of a single flier, we’ve learned something about the office supply budget.

---

## <a name="ng061-s3-b"></a>[3. A hundred clean beds in a room with one mattress](#ng061-s3-a) ↩

The night clerk at an invented help desk has a list of offers. A family wants a room where a child can get to the bathroom without using stairs.

The top match is perfect. It has been posted by a guesthouse, copied by a community calendar, included in a newsletter and quoted in dozens of copies of a resource guide.

The first twenty hits all contain a picture of the same quilt.

The clerk calls. The room was taken yesterday. There’s another offer at position 101. The woman who posted it wrote “back bedroom, door straight into the yard” and put the bathroom information in a reply.

The search engine worked astonishingly well at its assigned task. It found twenty highly relevant documents. Whoever decided to stop after twenty has just let a photocopier decide where a kid sleeps.

A programmer removes exact duplicates. The newsletter changes its sign-off every week. The next run returns nineteen quilts and an announcement about a lost terrier.

A second programmer groups offers by address. Beautiful. One offer per building. The building with six independent hosts has just lost five of them.

The clerk asks the question the system needed at the beginning.

“Are these people offering the same room for the same night?”

An actual offer can have several descriptions. A single address can have several offers. A single offer can cover several nights and have only one night left. To answer the family’s question she needs the host to confirm which room is free, when it can be used and what’s between that bedroom and the bathroom. She also needs to ask the family what else matters.

The family wants to know whether the dog can come.

Well, well, well. Look who’s back.

---

## <a name="ng061-s4-b"></a>[4. A toaster beats the entire animal kingdom](#ng061-s4-a) ↩

<a name="061-q2-a"></a>[Gemini 061 · 2](#061-q2-b)

> The word *dog* only means something because of its <a name="061-q2-txt"></a>[living percentages of connection](#061-q2-read) to *wolf*, *cat*, *loyal*, *bark*, and *home*. A 5-word sentence only makes sense because of the web of human experience surrounding it.

<a name="061-q2-b"></a>[Gemini 061 · 2](#061-q2-a) ↩

<a name="061-q2-read"></a>[living percentages of connection](#061-q2-txt) ↩

Imagine clicking DOG in three places.

In a children’s book about animals I’d love to see the wolf. At the help desk, the most useful next link might be the one host who’ll take an elderly terrier. In a particular family’s photo album, the first thing that comes up ought to be a toaster.

When the little girl was four, the toaster made a bang and the dog started barking at the ceiling. For six years afterward somebody had to tell him the toast was coming. Her father would stand in the doorway every morning and make a formal announcement.

“His Majesty is advised that the bread is about to appear.”

If I’ve got a million sensible associations and no way for a family to tell me that story, my map is going to be useless for one of the funniest things they mean by DOG.

That’s one way I understand the ambition in Gemini’s essay. I want a clickable neighborhood that can change when the person in front of it supplies one memory. I also want the family to be able to keep the memory to themselves. They can ask whether the room takes pets without training a machine on the history of their kitchen.

---

## <a name="ng061-s5-b"></a>[5. A small request for the person building the button](#ng061-s5-a) ↩

Let me see the raw score, the list over which the percentage was computed and the thing each entry stands for. Let me choose whether to group copies. When I do, show me what got tucked away so I can recover a second host at the same address.

Then give me a way to tell you that the best result was wrong. The host who mentioned the yard has two steps down to the bathroom. The other family in the building has a room on the ground floor and will take the dog for three nights. The clerk confirms the arrangement. A volunteer brings dinner. The parents arrange the next call before their stay ends.

Here’s a rather important thing about the little girl. She’s allowed to spend the whole drive complaining that the dog is breathing on her. She can do that even though six adults just went to considerable trouble to keep him with her.

When they reach the house, the host offers to make toast.

The girl puts her bag down.

“Hang on. Somebody has to tell him.”

The host could click DOG a thousand times and never get the next sentence. She waits.

I think that’s a rather fine place for the machine to stop predicting.

---

**Technical note** · [SciPy’s definition of softmax](https://docs.scipy.org/doc/scipy/reference/generated/scipy.special.softmax.html) supplies the calculation. [Sentence Transformers’ similarity examples](https://www.sbert.net/docs/sentence_transformer/usage/semantic_textual_similarity.html) show pairwise scores. A search tool can rank those scores directly. The experiment deliberately normalizes over a list containing repeated entries. It makes no claim that every search engine does this or that a language model’s next-token probabilities are a list of its nearest documents. See also [What Is Inside the Word Dog?](../general-reflections/what-is-inside-the-word-dog.md).

↩ Reactions to Gemini Neon · [Astra Mega Deep Dive on Gemini Neon 061](README.md#read-061)

↩ Gemini Neon · [Astra Mega Deep Dive on Gemini Neon 061](../../Gemini%20Neon/README.md#read-061)

↩ Astra 6.3 · [Astra Mega Deep Dive on Gemini Neon 061](../README.md#read-061)

<!-- source-blob 506d3dd21a0adba8cce512ebee050086721ba656 -->
