<a name="walk-astra-b"></a><a name="walk-index-b"></a>

# What Is Inside the Word Dog?

*An Astra Mega Deep Dive into the difference between a word that comes to mind, a sentence that describes the same event and a reply that lets someone know you heard them.*

There is a door inside the word *dog*.

I can tell you exactly how I put it there. I made a box marked DOG. I put a hundred cards inside it. Eight say WOLF. Two say CAT. I made nine other boxes. You can open every one, count every card, and check that there is no card in the dog box with the word DOOR written on it.

Draw twice, following the word on the first card to the next box, and the door becomes the second most likely place to end up.

**How can something have a zero percent chance of being your first thought and a 15.44 percent chance of being your second?**

I made a little book you can actually click through. Its numbers are invented so we can account for every step. Later we’ll look at what researchers have measured in people.

<a name="walk-back"></a>**[Open DOG](dog-to-wolf/field-guide.md#draw-dog)** · [Open WOLF](dog-to-wolf/field-guide.md#draw-wolf) · [Try five words](dog-to-wolf/field-guide.md#puzzle)

[Experiment code](dog-to-wolf/explore.py) · [Recorded results](dog-to-wolf/findings.json)

If you like, try it before reading on. Start at *dog*, tap *wolf*, then *pack*. Come back to *dog* and switch from *One draw* to *Two draws* to *Similar boxes*. Each change asks a different question of the very same cards.

<a name="s1-top"></a>[1. What exactly could eight percent mean?](#s1)

<a name="s2-top"></a>[2. Clicking changes the question](#s2)

<a name="s3-top"></a>[3. The door that was never in the box](#s3)

<a name="s4-top"></a>[4. How much of a dictionary can fit inside a word?](#s4)

<a name="s5-top"></a>[5. The five words that turned the dog around](#s5)

<a name="s6-top"></a>[6. How many responses are there?](#s6)

<a name="s7-top"></a>[7. Where the lists live in a language model](#s7)

<a name="s8-top"></a>[8. What a human mind might be doing](#s8)

<a name="s9-top"></a>[9. How to find two lines among 102,080](#s9)

<a name="s10-top"></a>[10. How to search for words nobody typed](#s10)

<a name="s11-top"></a>[11. What I would put underneath the percentages](#s11)

<a name="s12-top"></a>[12. The word the visitor was looking for](#s12)

---

## <a name="s1"></a>[1. What exactly could eight percent mean?](#s1-top) ↩

I can picture a machine that says *dog is eight percent wolf*. I’d put one more line underneath the number.

**Eight percent of what?**

Suppose a hundred people each get one chance to say the first word that comes to mind when they hear *dog*. Eight say *wolf*. That gives us a measured response frequency under particular conditions. We could repeat it tomorrow in a room full of veterinarians, in a room full of children who just heard a story, or in a different language. Now we have a question about which associations travel between groups.

Suppose instead I look up a hundred appearances of *dog* in a book. Eight have *wolf* within ten words. That tells me about the author, the subject and the window of text I chose. A book about a little dog whose best friend is a refrigerator could give me astonishing evidence of an association between dogs and major appliances.

Or suppose a language model receives the beginning of a sentence and assigns eight percent of its next-token probability to a token that spells *wolf*. That measurement belongs to a particular model, prefix and prediction step. Change one word in the prefix and you’re free to get a very different number.

One more possibility. I give a search engine several candidates, obtain scores for them, and turn those scores into shares of a total. I can make eight percent shrink to four percent without moving *dog* or *wolf* an inch. I just have to double the total weight of the candidates competing for the same hundred percentage points.

Each of these machines could print **8%** honestly. Swap their labels and you could spend an afternoon believing you had discovered something about dogs when you had actually discovered what the librarian put on the shortlist.

Our ten boxes use the first idea in miniature. I wrote the responses myself. It’s a fictional survey with every count disclosed.

---

## <a name="s2"></a>[2. Clicking changes the question](#s2-top) ↩

Inside DOG are thirty copies of *home*, twenty-six of *puppy*, twenty-one of *leash*, thirteen of *pack*, eight of *wolf* and two of *cat*.

Click [wolf](dog-to-wolf/field-guide.md#draw-wolf). Now *pack* is first with 33 cards. *Dog* comes back with 25. Then *howl* with 22, *forest* with 16 and *home* with 4.

Here’s a fact worth keeping in your pocket for the rest of the essay.

**Dog takes you to wolf eight percent of the time. Wolf takes you to dog twenty-five percent of the time.**

I can draw an arrow from one word to the other and give the return journey a different weight. That’s a directed, weighted graph. A page of numbers with one row per starting word and one column per destination contains the same information. Divide the counts by a hundred, each row sums to one, and we have a transition matrix.

Now imagine a different operation. Put a pin marked DOG and a pin marked WOLF on a map and measure the distance between them. Turn the ruler around. You get the same length. The same thing happens with ordinary cosine similarity between two fixed vectors. One symmetric measurement can’t, by itself, be both eight and twenty-five.

It’s possible to start with symmetric scores and get unequal shares by dividing by a different total in each row. It’s also possible to give a word two different roles, with one vector when it asks a question and another when it’s a candidate answer. The mechanism matters.

There’s a lovely practical distinction hiding in the word *click*. If a machine draws a card from DOG, *wolf* has an eight percent chance of coming up. If you deliberately tap *wolf*, you’re there. You just supplied a decision that the card counts didn’t make for you.

If you tap a second time because you want to know why the wolf keeps looking back at the house, the computer knows your route. It still has quite a bit to learn about your question.

---

## <a name="s3"></a>[3. The door that was never in the box](#s3-top) ↩

Imagine that you do let the machine make both choices. Take a card from DOG, replace it, and draw from the box it names. Every box has exactly one hundred cards. We can account for all ten thousand possible pairs of numbered draws without relying on luck.

There are three routes from *dog* to *door* in two draws.

Thirty cards point to HOME. Forty-two cards there point to DOOR. That gives 30 × 42 = 1,260 ways.

Twenty-one point to LEASH. Twelve there point to DOOR. That gives 21 × 12 = 252 more.

Two point to CAT. Sixteen there point to DOOR. That gives 2 × 16 = 32 more.

Add them. We have 1,544 ways out of 10,000. That’s [15.44 percent](dog-to-wolf/field-guide.md#two-dog). The only destination that beats it is *dog* itself at 41.17 percent.

There’s a familiar mathematical name for the work we just did. If P is our transition matrix, we looked up the dog-to-door entry of P × P. Each multiplication follows one route. The addition brings together different ways of arriving at the same place.

If I had kept only the top two answers in DOG, I would have thrown away both the leash route and the cat route. Even the original eight copies of *wolf* would have disappeared. There’s a cost to making a page look tidy.

Now switch to [Similar boxes](dog-to-wolf/field-guide.md#shape-dog).

*Door* wins outright.

The question this time is which other box has a distribution of answers most like the answers in DOG. Both put considerable weight on *home*. Both include *leash* and *cat*. We looked across all ten possible answers and compared the resulting patterns. DOOR scored about 0.651, CAT 0.544 and WOLF 0.233.

Is a door a closer biological relative of a dog than a wolf is?

The absurdity is useful. I’ve given the computer a precise, reproducible definition of closeness. I’ve given it no biology whatsoever. It has found something about the domestic setting I wrote into the cards.

We have three perfectly consistent statements about the door. It is absent from the first list. It is second on the next list. It wins the third.

Before we accuse the computer of changing its mind, we have to notice that we changed the question.

---

## <a name="s4"></a>[4. How much of a dictionary can fit inside a word?](#s4-top) ↩

Here’s one way to take the phrase *all these other words within it* quite literally.

Give every possible answer its own column. Write DOG’s ten counts in order. That row of ten numbers is a vector. You can ask how often it points to *wolf* by reading one position. You can compare it to CAT’s row without ever meeting either animal.

To reproduce the comparison I used, multiply corresponding entries of the two rows and add the products. That’s their dot product. Divide by the product of their lengths, where length is the square root of the sum of squared entries. That’s cosine similarity. Double every card count in one box and the cosine stays exactly the same. That’s useful when one box has more responses than another and it’s the pattern we care about.

An explicit row like that gets very large when the vocabulary grows. A hundred thousand words, each with a separate number for every word in the vocabulary, would require ten billion numbers. At four bytes each, that’s 40 billion bytes. We could drop the zero entries and store just the destinations we actually saw. That can save a great deal if there are very few of them per word.

Here’s a more ambitious idea. Suppose a thousand animals keep appearing in similar situations. Instead of laboriously recording their relation to each possible situation separately, can we find a small number of numerical coordinates that let us *predict* many of those relationships?

Give each word 300 learned coordinates. A hundred thousand such vectors take 30 million numbers, or 120 million bytes at four bytes each. Give each possible answer a second vector of the same size and we’re up to 240 million bytes. The two collections can produce ten billion pair scores by taking dot products whenever we need them.

There’s a mathematical price. A table of raw scores produced that way has rank at most 300. The reason is that each row is a weighted mixture of the same 300 patterns across all the answer words. An arbitrary table of independent exceptions may need many more. Normalizing the scores afterward changes the mathematics, so that rank limit applies to the raw dot products.

This gives us a very concrete sense in which one word can carry the potential for a hundred thousand answers without containing a hundred thousand individually written percentages. **Part of what makes the word useful lives in the machinery it shares with all the other words.**

[Early work on learned word vectors](https://arxiv.org/abs/1301.3781) explored how to learn useful representations from text. A modern language model has much more going on. The small arithmetic example above is one way of seeing why learned coordinates can be economical. Those byte counts cover just the stated arrays.

It’s tempting to open coordinate 71 and hope to find an eight percent wolf sitting there. We can rotate all the vectors together, change the values of individual coordinates and leave every dot product unchanged. The relationships can be perfectly stable while our story about what happens to live at address 71 falls apart.

---

## <a name="s5"></a>[5. The five words that turned the dog around](#s5-top) ↩

Now let’s try a whole line.

> The dog followed the boy.

A search engine opens a drawer with two exceptionally interesting cards in it.

> The boy followed the dog.

> A hound trailed a lad.

The first one uses every word we gave it, including both copies of *the*. The second shares zero words. Imagine turning these three sentences into a little film. Where do you place the camera if it has to travel behind the dog and keep the boy in view?

The first result has put the boy behind the dog. The camera operator needs new instructions.

I wanted to know how thoroughly a search system could succeed at matching the vocabulary while failing at the job of staging the scene. So I wrote a miniature play with eight characters. Each has two names. In this play the hound is the dog and the lad is the boy. Each character can follow any of the other seven. That makes 8 × 7 = 56 ordered events.

I wrote two five-word descriptions of every event, one in each vocabulary. That makes 112 lines.

For each of the 56 lines in the first vocabulary, I removed the query itself and asked the search program to rank the remaining 111 lines. A word can be spent only once. If both sentences have two copies of *the*, we count two matches. Five matches out of five earn 100 percent.

The shape of the result was exactly the same for every query.

**One** candidate shared all five words. It put the wrong character in front.

**Twenty-four** shared four words. They kept one of our characters and replaced the other.

**Thirty** shared three words. They preserved *the*, *followed* and *the*, with an entirely new cast.

**Fifty-six** shared no words. The only correct retelling was tied down there with the other fifty-five.

There’s a sobering consequence for a two-stage search system. Imagine that a brilliant reader, perfectly capable of understanding what happened, gets to examine the fifty best results. You pay for more compute and increase its allowance to fifty-five.

**It still has zero chance of selecting the right retelling from those results. The first program buried the answer before the brilliant reader arrived.**

I wrote a second reader. It knows the eight pairs of names. It takes the second word as the follower, the fifth as the person or animal out in front, and looks for the same pair in the same order. It recovered the unique alternate telling in all 56 cases.

I gave it the cast list and the grammar. The vocabulary search had neither. The exercise tells us exactly what information made the difference in this invented world. It says nothing about the general English ability of any commercial model.

Give my second reader *The boy was followed by the dog* and it needs repairs immediately. An English reader has a way to hear the same event through a change in grammatical voice. Our little play has only one stage direction.

[Try the two readers and a third possibility.](dog-to-wolf/field-guide.md#puzzle)

---

## <a name="s6"></a>[6. How many responses are there?](#s6-top) ↩

I love this question because the number changes dramatically depending on the one instruction you give the machine.

If you must reuse precisely the words in *the dog followed the boy*, there are 5 × 4 × 3 × 2 × 1 arrangements before accounting for the two indistinguishable copies of *the*. Divide by two. That leaves **60 distinct strings**, including the original. All sixty score a perfect five out of five for vocabulary. Very few would make good English. Ask the machine to return the closest match and it has a sixty-way tie.

If you search our little play after removing the query, there are **111 candidates** and one perfect vocabulary match.

If you allow any five words from a list of a hundred, with repetition, there are 100 × 100 × 100 × 100 × 100 = **10 billion strings**. Nothing in that count tells us which sound natural.

If you let the answer go on for as long as it likes, there’s no finite maximum number of possible strings in the mathematical exercise. A real system has a vocabulary, a context limit, stopping rules and a budget.

Now consider the question a person in the room might ask.

> Did he know it was there?

Zero shared words with our five-word sentence. As an invitation to continue the story, it might be the most interesting thing anybody has said all day.

If he knew, perhaps he was deliberately taking the long way home so the dog could keep up.

If he didn’t, perhaps the next scene is the boy opening his front door, hearing an extra set of feet on the porch and turning around.

A vocabulary match measures the material the two sentences share. A paraphrase preserves what happened. A good question can go straight for the piece of the story the first sentence *didn’t* tell us.

I’d give your machine all three buttons.

---

## <a name="s7"></a>[7. Where the lists live in a language model](#s7-top) ↩

Imagine we pause a text-generating transformer at three different moments and ask it to show us a list.

**Before it reads the sentence**, we could inspect its input embedding table. Each token has a learned vector. We can pick one and compute which other rows point in similar directions. A token might be a whole word, part of one, punctuation or a piece that includes a space. Five ordinary words needn’t occupy five token positions. Results from this inspection depend on which representation and comparison we choose.

**While it reads**, a particular attention head can form a different list. At one position, it uses a query vector to score keys at the positions it can see. After scaling and normalization, the resulting weights blend information from value vectors. The [Transformer paper](https://arxiv.org/abs/1706.03762) gives the mathematical construction.

Our sentence has two occurrences of *the*. A head can give the first occurrence a different weight from the second. A position in a sentence is a wonderfully different thing from an entry in a dictionary. In a causal decoder, a position can ordinarily use its own and earlier positions. At the end of the line the model can use the whole preceding scene.

A list of attention weights comes from a particular layer, head, position and input. It describes one operation in a much larger calculation that also involves other heads, feed-forward transformations and information carried forward from earlier layers. Reading one such list off the screen doesn’t establish why the whole system answered as it did.

**When it is ready to continue**, the model can produce scores over the token vocabulary. The usual softmax takes the exponential of each score and divides it by the sum of all those exponentials. Now we have numbers that add up to one. This is a prediction over possible next tokens given the prefix. A token can be very likely even if its nearest dictionary neighbors have little to do with the words in the question.

Here’s the fun of watching the list regenerate. Start with *The dog followed the boy*. Add *because*. A reason is coming. Instead add *until*. We’re waiting for a boundary in time or space. Add a period and *Why*. Now someone might be asking for the reason. We’ve barely touched the original vocabulary and changed the work the next word has to do.

To score a particular continuation, multiply the probability of the first token by the conditional probability of the second given the first, then by the probability of the third given the evolving prefix, and so on. Include the stopping event if the question is about ending exactly there. [Jurafsky and Martin’s treatment of language models](https://web.stanford.edu/~jurafsky/slp3/7.pdf) develops generation from next-token prediction.

Even choosing the most likely next token at every step can miss the most likely two-token sequence. Suppose A has probability 0.6 and B has 0.4. After A, the best available second token has probability 0.5. After B, the best has 0.9. The best path through A gets 0.30. The best through B gets 0.36. The first step that looked worse opened a better continuation.

There’s our little clicking machine again, with one enormous change. In the boxes, the next list depends only on the name of the current box. A language model can use the route you took to get there.

*They heard a wolf.*

*The actor played a wolf.*

The cursor reaches the same animal. One reader is waiting for a sound in the trees. The other wants to know who made the costume.

---

## <a name="s8"></a>[8. What a human mind might be doing](#s8-top) ↩

Here’s where I’d pull three chairs up to the same table.

In the first chair sits a researcher with a stopwatch. The person across from her has a simple job. Decide whether a string of letters is a word. How quickly does a person recognize *nurse* after seeing *doctor*? What happens after an unrelated word?

In a [study of semantic context](https://pubmed.ncbi.nlm.nih.gov/21331872/), Tweedy, Lapinski and Schvaneveldt reported that the benefit of a related context varied with how often the experiment presented related pairs. That’s a fascinating complication for the idea that there might be one permanent number connecting two words. Something about the larger situation mattered to how much one word helped with the next.

In the second chair sits a researcher asking people which words come to mind. This is strikingly close to the proposed interface. The [University of South Florida association norms](https://digitalcommons.usf.edu/psy_facpub/2437/) include forward and backward strengths. The English [Small World of Words project](https://pubmed.ncbi.nlm.nih.gov/30298265/) collected responses to more than twelve thousand cues and allowed multiple answers. Its researchers found that measures based on activation spreading through the network were useful for predicting people’s judgments of similarity.

There is a reason to care about the second and third answers. If I get one answer and it’s *cat*, I may walk away with a very tidy account of what *dog* means to you. If you’re allowed to continue and your next two answers are *porch* and *December*, we have the beginning of a very different investigation.

In the third chair sits someone trying to remember one particular afternoon.

> I can’t picture the house. I’ve tried the address, the name of the street, even a photograph of the living room. What I remember is that we used to lift the latch because it scraped the bottom of the gate.

Imagine the interviewer saying, “Was that the gate the dog used to push open with his nose?”

Suddenly there’s a garden. A person in the garden. A conversation that took place in it.

That scene is invented. The research question behind it has a long history. [Tulving and Thomson’s work on encoding specificity](https://eric.ed.gov/?id=EJ083912) asks us to consider the relationship between a cue at retrieval and the way the event was originally encoded.

A cue that’s weak in a large public survey can be extraordinary for the one person who was there. And a vivid recollection can still contain errors. Helping someone bring a story to mind and establishing which events occurred are separate jobs.

I wouldn’t claim that we’ve found a little table of percentages stored in anyone’s head. We have several kinds of evidence. We can measure what someone says first, how rapidly they recognize a word, what one cue brings back and how they judge the resemblance between two things. Each task gives us a different window.

A particularly interesting experiment would let the same person walk the same network twice. On the first trip ask for the word that comes most readily. On the second ask for the word that brings back the clearest scene. Record their choices, how long each took and what, if anything, they wanted to say about the difference.

I’d be very interested in the places where the paths split.

---

## <a name="s9"></a>[9. How to find two lines among 102,080](#s9-top) ↩

I wanted to give the speed question a stopwatch of its own.

I expanded the cast to 320 labels. Each can follow any of the other 319. That makes 102,080 records. I shuffled them. Every line still takes the form *the X followed the Y*, so the program stores only the two parts that vary.

The first method scans all 102,080 records per question. Find every record mentioning the two actors in either order. There will be exactly two. We know before we begin that one has the dog in front and the other has the boy in front.

The second method does work before the reader arrives. Make a list for DOG containing the location of every record where the dog appears. Make one for BOY. Do that for every actor. Each list has 638 entries, 319 appearances in each role.

Now take the intersection of the DOG and BOY lists. Exactly two record numbers survive. Open those two records and inspect the order if you want the particular event.

That’s the idea of an [inverted index](https://nlp.stanford.edu/IR-book/pdf/01bool.pdf). I know where to find every word in each line. Turn the relationship around and I know where to find every line that contains each word.

For this run I stored the lists as Python sets. I checked that both methods found exactly the same two record numbers for each of 24 queries. I also checked that looking at the order left one correct scene. Then I timed five batches of the same 24 queries with each method, after warm-up. The times below are medians for a whole batch, through finding the two records.

Scanning took about **137.26 milliseconds**.

Intersecting the prepared sets took about **0.28 milliseconds**.

Building the index took about **67.99 milliseconds** before any of those lookups. It stored 204,160 record-number occurrences in addition to the original records. Python sets also use memory for their internal structure.

Imagine somebody asking just one question and then throwing the entire collection away. At these timings, the scan averaged about 5.72 milliseconds per question. Building the index for that one reader would have been a terrible deal. At roughly twelve queries the up-front cost would be covered if these averages held.

On a second run the scan took 130.96 milliseconds, the indexed lookups took 0.46 milliseconds and construction took 66.99 milliseconds. Even on the same machine, repeating the experiment moved the numbers. The linked results file preserves the first run.

These timings belong to this implementation on one machine. A Python loop competes with a built-in set operation. The records are short, each actor is equally frequent, everything is in memory, and we skip parsing the three words common to every line. There’s no disk read, network, full-text ranking, sentence encoder or LLM in the timed work. I’d expect the numbers to move with every one of those choices.

What travels well is the question. **How much work can we do once, while the shelves are being built, so the next visitor can go straight to the two lines worth reading?**

---

## <a name="s10"></a>[10. How to search for words nobody typed](#s10-top) ↩

The fast index has a serious problem. Ask for *hound* and *lad* in an archive that uses only *dog* and *boy* and it can return an empty result in a breathtakingly short time.

One repair is to give the index a dictionary of aliases. Another is to build a second path into the same collection.

An encoder can turn each passage into a vector before anyone asks a question. When a question arrives, encode it too and compare it to the stored vectors. [Sentence-BERT](https://aclanthology.org/D19-1410/) is an example of work aimed at producing sentence embeddings that can be compared efficiently. The expensive work on the archive can be reused.

Now imagine a million passages and 768 coordinates per passage. With four-byte values the bare vectors occupy 3,072,000,000 bytes, about 3.07 GB in decimal units. That leaves out the text, the encoder, document identifiers and any extra search structure. A straightforward comparison of the query with every stored vector involves 768 million coordinate pairs. On suitable hardware, going straight through a dense array can be competitive. It gives us a useful exact reference.

Or we can spend more storage and construction time on links between nearby items. This is the part of the thought experiment that comes closest to clicking repeatedly. In a graph search method such as [HNSW](https://arxiv.org/abs/1603.09320), upper layers can take you across the collection in large steps. Lower layers let you investigate nearby candidates more closely. The search can keep several promising alternatives in play.

There is one crucial difference between a reader wandering from *dog* to *wolf* to *pack* and an engine looking for the particular line you typed.

**The search engine keeps the original question.**

When deciding which place to visit next, it can score candidate destinations against the original query. When you click *wolf* in our book, *wolf* becomes the new question. If you click *pack* and then *forest*, you may be quite pleased to end up talking about trees.

That would be a disappointing result if you had asked a search engine to find your missing dog.

Approximate search can miss a true neighbor. Quantizing vectors, which stores coordinates or groups of coordinates in fewer bits, can change which item looks nearest. The [Faiss index guide](https://github.com/facebookresearch/faiss/wiki/Guidelines-to-choose-an-index) describes practical choices among exact search, graph structures and compressed representations.

I’d check two numbers separately. First, of the ten nearest vectors found by exhaustive comparison, how many did the fast method recover? Second, how many of those ten passages actually answer the human question? You can score ten out of ten on the first test while every single result puts the wrong character out in front.

For a real collection, I’d take candidates from the exact word search and the meaning search, combine them, and let a more careful reader examine the original passages alongside the question. Give unusual names an exact route. Give paraphrases a route of their own. Ask the final reader to check roles, time and negation. Keep the source passage available so the person searching can inspect the decision.

That arrangement also lets us ask, when an answer goes missing, whether the archive lacked it, the search left it out, or the reader had it right there on the desk and misunderstood it.

---

## <a name="s11"></a>[11. What I would put underneath the percentages](#s11-top) ↩

I’d give the reader a little switch called *Keep my question*.

Leave it off and every word opens a fresh world. You start with DOG and end up reading about the construction of forest trails. That’s a terrific afternoon if you came to wander.

Turn it on and the line you started with stays visible at the top of the page. If you click *wolf*, the page can show both the things closest to *wolf* and the things that help answer your original question about *dog*. You should be able to see which route brought a passage to you.

Then I’d add a button I want more than either of those.

**Show me what would change the answer.**

Let me take *The dog followed the boy* and drag the two characters into each other’s places. Preserve all five words. Did the result change?

Let me replace every word with an alternate telling. Preserve the event. Did it stay the same?

Let me put *never* before *followed*. Did the machine notice that something it had just confidently described is now being denied?

This brings me back to [The Daughter Who Heard Two Silences](the-daughter-who-heard-two-silences.md). There we changed a flag and the little model kept its answer. We changed the seventh beat and the answer turned around. That told us something important that we couldn’t learn from watching a single high percentage on the screen.

Word neighborhoods could become a way of investigating another model. Let two large models supply alternate descriptions of an event. Ask for changes that preserve the event and changes that reverse it. Check the descriptions against the source, then train a smaller reader to decide which changes matter. Examine what happens on unfamiliar events and unfamiliar vocabulary. Compare it to direct search, a hand-written rule where one exists, and the larger models themselves.

I’d also give the same examples to a group of people. Separate the question *Which two lines sound most alike?* from *Which two lines would you film the same way?* from *Which line would you most want somebody to say next?* Record where the judgments diverge. A single averaged score could bury the very pattern we came to study.

[Clicking from dog to wolf](../../opus-5.5/general-reflections/clicking-from-dog-to-wolf.md) imagines the pleasure of discovering a whole neighborhood of ideas behind one word. The part I’d linger over is the instant the reader decides to leave the neighborhood. We might learn as much by asking why they skipped the first nine suggestions as by measuring the strength of the tenth.

---

## <a name="s12"></a>[12. The word the visitor was looking for](#s12-top) ↩

A woman is at the desk in a library where the new machine has just been installed.

She types five words.

> We ate together every night.

The librarian watches the screen bring up recipes, dinner tables, a little history of communal kitchens. The woman presses *together*. The machine offers *family*. She tries *family*. Now she has photographs, reunions, children, holidays. She goes back.

“Can you make it give me the words that are missing?”

The librarian looks at the five words again.

“Do you remember a few more from the book?”

“It’s not from a book.”

He pulls a chair around so they can see the screen from the same side.

“Have you had supper tonight?”

“Yes. There’s a whole pan of it in the refrigerator.”

“Are you going home after this?”

“Yes.”

He waits a little.

“Who used to be there?”

She puts a finger on *we*.

“My sister. We had this thing where we’d tell each other what we’d almost said to somebody that day. The stuff we thought better of. Sometimes by the time she finished telling me why she hadn’t said it, she’d changed her mind and she’d go call the person.”

“Was there something you almost said today?”

She laughs.

“I’ve been carrying it around since breakfast.”

He glances up at the clock.

“I’ve got twenty minutes before I have to go back upstairs. I’d like to hear it if you want to tell me.”

There’s food in the refrigerator. There’s a home she can return to. The third need, deep, meaningful, emotionally and spiritually expansive conversation, has a remarkably precise shape in this room. There used to be somebody interested in the sentence that never got spoken. She misses getting to be that person for her sister, too.

The librarian could have guessed quite a few things wrong. She could have been looking for the name of a cookbook. She could have wanted to be left alone. A question gave her room to tell him which way to go. He offered time he actually had. She could take it or leave it.

Look again at the word he clicked.

*We.*

In a collection of millions of pages, that little word might appear so frequently that we’d give it very little weight in a search. Almost every shelf has it. It does a poor job of telling one document from another.

In that particular room it held two chairs, a pan of supper, a telephone, a daily examination of conscience and the sentence somebody had been waiting since breakfast to say.

If I were building the machine, I’d want it to be very fast.

I’d also want it to be possible to stop on that word.

---

## Check the work

The [clickable guide](dog-to-wolf/field-guide.md) is a set of linked pages within one Markdown file. You can follow the links directly on GitHub. The rankings are calculated in advance. You don’t need an account with a model provider or a running server.

The [Python file](dog-to-wolf/explore.py) contains the ten invented sets of cards, all 112 lines in generative form, both five-word rules and the timing experiment. I ran it with Python 3.12.16. It uses only the standard library. From its folder, run `python explore.py --time` to recreate the guide alongside the script and print the measurements. Leave off `--time` to skip the speed test. The [recorded output](dog-to-wolf/findings.json) preserves the original timings. Expect different times on a different run.

The percentages in the guide describe fictional card draws. The cosine values are unitless comparisons. Vocabulary scores count shared word occurrences. The alternative reader uses a supplied cast list. The conversational reply is an editorial choice. The timings measure exact retrieval of two records by actor names. None of these are measurements of a person’s internal thoughts or an LLM’s private states.

---

↩ General Reflections · [What Is Inside the Word Dog?](README.md#walk-index-a)

↩ Astra 6.3 · [What Is Inside the Word Dog?](../README.md#walk-astra-a)
