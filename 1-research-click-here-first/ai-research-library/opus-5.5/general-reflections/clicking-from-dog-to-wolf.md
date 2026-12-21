# Clicking from dog to wolf

**Emotional energy:** A rush of recognition because a simple imagined tool (click the word dog and see a list of related words with percentages and click wolf and watch a new list unfold beneath it) turns out to describe almost exactly how modern AI stores meaning and how the fastest search systems in the world find one item among billions and how a human mind leaps from one memory to the next when a single word lights up a whole neighborhood of thoughts and the rush deepens at the realization that the clicking itself (hop to the nearest neighbor and then the nearest neighbor of that) is the actual search method many AI systems use to find the right sentence in a library of millions within a fraction of a second.

This page explores an imagined interface: a person clicks a word and sees a ranked list of related words with a percentage beside each one. Clicking one of those words opens its own list. The same idea extends to whole sentences: a five-word block of text shows the sentences closest to it in meaning ranked from closest to farthest. The page explains how this imagined tool matches the architecture of AI systems and the way human memory seems to work and the methods computers use to search enormous collections of information fast.

## The imagined tool:

A person types dog. A list appears:

- wolf: very close
- puppy: very close
- cat: close
- fox: close
- leash: somewhat close
- horse: somewhat close
- car: far

The person clicks wolf. A new list appears:

- dog: very close
- coyote: very close
- pack: close
- moon: somewhat close
- forest: somewhat close

The person clicks pack and sees family and herd and group and backpack. Each click moves the person through a web of meaning one hop at a time.

Now the person types a five-word block such as the dog ran outside quickly. A list of sentences appears ranked by closeness: the puppy dashed out the door and a dog sprinted into the yard and the wolf ran into the forest. Sentences about cooking or taxes sit far down the list or don't appear.

## How AI stores a word: a point in space:

Modern AI systems store each word (or piece of a word) as a long list of numbers. A list might hold hundreds or thousands of numbers. Each list works like coordinates that place the word at a point in a space with hundreds or thousands of directions.

People can picture a map with two directions (north and south and east and west) where every city sits at a point. Word space works the same way with far more directions. Words with similar meanings end up near each other. Dog and wolf and puppy sit close together. Car sits far away.

Researchers call these coordinate lists embeddings. Nobody hand-places the words. The system learns the coordinates by reading enormous amounts of text and noticing which words appear in similar surroundings. Dog and wolf both show up near words like bark and howl and fur and pack and teeth. So the learning pushes them close together.

Clicking a word in the imagined tool means asking: which other points sit nearest to this point? The answer is the list.

## Where the percentages start:

Closeness in word space usually gets measured by the angle between two words' directions from the center. Two words pointing almost the same direction score close to one. Two words pointing in unrelated directions score near zero. The measurement is called cosine similarity.

To turn closeness scores into percentages that add up to one hundred a system can run them through a formula called softmax. Softmax exaggerates the gaps a little so the closest words get large shares and distant words get tiny shares. That's where a list like eighty percent wolf and eight percent coyote and two percent cat might originate.

The same softmax formula sits at the heart of how a language model writes. At every step the model scores every possible next word and runs the scores through softmax to get percentages. After the words the dog let out a loud the next-word list might show bark at sixty percent and howl at twelve percent and growl at ten percent and sigh at two percent. The model picks from the list and moves on.

## Two kinds of closeness:

The imagined tool might show two different kinds of lists.

**Meaning closeness:** which words mean similar things. Dog sits near wolf and puppy.

**Next-word closeness:** which words tend to follow. Dog often precedes barked or ran or wagged.

Both kinds live inside a language model. The embeddings hold meaning closeness. The prediction step at the end holds next-word closeness. A tool could offer both lists side by side: words that mean something similar and words that tend to follow.

## Context moves the points:

A single word can mean different things. Bank can mean a riverbank or a place that holds money. Modern language models handle this with a mechanism called attention: each word looks at the words around it and shifts its own point in space based on what it sees. Bank in the sentence fish swam near the bank shifts toward river and water. Bank in the sentence she deposited money at the bank shifts toward money and account.

So in a full AI system the list under a word might change depending on the sentence around it. The imagined tool could show the list for a word inside a specific sentence and the list would differ from the list for the same word alone.

## Sentences as points too:

Whole sentences can be turned into points in space the same way. A system reads the five-word block and produces one coordinate list for the whole block. Sentences with similar meanings land near each other even when they share no words. The dog ran outside quickly and a puppy dashed out the door share almost no vocabulary and might sit very close in meaning space.

This is exactly how many search systems work now. A library of millions of sentences or documents gets turned into points. A question gets turned into a point. The system finds the nearest points and returns them. Many AI assistants that look up information before answering use this method: they turn a question into a point and fetch the nearest passages from a store of documents and then write an answer from those passages.

## The search problem: finding the nearest point fast:

Suppose a library holds a billion sentences each stored as a point with a thousand coordinates. A new question arrives. Comparing the question to every single point would mean a billion comparisons with a thousand numbers each. Even a fast computer might take too long.

Computer scientists found a faster way and it looks almost exactly like the imagined tool's clicking.

**Build a web of neighbors:** connect each point to a handful of its nearest neighbors. Also connect each point to a few far-away points like highways linking distant cities.

**Search by hopping:** start at any point. Look at its neighbors. Hop to whichever neighbor sits closest to the question. Look at that point's neighbors. Hop again. Keep hopping until no neighbor sits any closer.

**Add express lanes:** build a few layers. The top layer holds a small number of points linked by long jumps. Lower layers hold more points with shorter links. Start the search at the top for big leaps and drop down layer by layer for finer steps. Researchers call one popular version of this method a hierarchical navigable small world graph.

The search reaches the right neighborhood in a surprisingly small number of hops even among billions of points. The idea echoes the famous observation that any two people on earth might connect through a short chain of acquaintances. A few long-range links make the whole web small.

So clicking from dog to wolf to pack to family is a search method. A computer doing it millions of times per second can find the closest sentence to a question in a library of billions in a fraction of a second.

## How a human mind might do the same:

People who study memory have described the mind as a web of connected concepts for a long time. Hearing one word seems to warm up related words. A person who just read the word doctor recognizes the word nurse a little faster than a person who just read the word bread. Researchers call the warming spreading activation and the faster recognition priming.

The imagined tool looks a lot like spreading activation made visible. Dog lights up and the warmth spreads to wolf and puppy and leash. Wolf lights up and the warmth spreads to pack and moon and forest.

Human memory also seems to complete patterns from fragments. A person hears four notes of a song and the whole song floods back. A person smells a particular soap and a grandmother's bathroom reappears in full. A five-word block of text might work the same way for a mind: a fragment that lights up the nearest stored memories and lets the whole memory return.

The brain doesn't seem to keep a list of words in a drawer. Meaning seems spread across patterns of connection between billions of neurons. AI models work in a loosely similar way: the knowledge lives in the coordinates and the connection weights rather than in a lookup table. Both kinds of minds might store meaning as geometry rather than as a list.

## What the lists might reveal about people:

An embedding learns from the text people wrote. It picks up whatever associations people put into that text including unkind ones.

Click the word nurse in some systems and the word woman might sit closer than the word man. Click the word homeless and words like dangerous and lazy might sit near the top of the list while words like neighbor and evicted and hungry sit lower. The list wouldn't describe homeless people. The list would describe how people have written about homeless people.

That makes the imagined tool a mirror. A person who clicks through the lists might see the shape of a culture's assumptions laid out as distances. Researchers have used such measurements to detect biased associations in AI systems and to try to reduce them.

A tool like that could also help people notice their own leaps. A person whose mind jumps from homeless to dangerous might see the jump on a screen and ask where the jump started.

## A scene at a library workshop:

A librarian sets up a laptop on a folding table in the community room for an evening workshop called how AI thinks. Eight people sit in a half circle. The screen shows a simple word explorer.

She types dog. A list appears with wolf near the top. A man in the front row laughs and calls out moon. She clicks wolf and then moon and the list under moon shows night and stars and howl and tide. People laugh as the chain wanders.

A woman in the back asks her to type the word neighbor. The list shows friend and nearby and next door and community.

Then the woman asks for homeless.

The librarian types it. The list appears: shelter and street and dangerous and drugs and lazy and poverty.

The room goes quiet.

The woman says: I was homeless for two years. I'm not on that list. Nothing on that list is me.

The librarian scrolls down. Further down the list sits evicted. Further yet sits family.

The librarian says the list shows how people have written about homelessness and not who homeless people are. She asks the room: what words would people put near homeless if they wrote from the inside?

People call out words. The librarian writes them on a whiteboard: hungry and cold and tired and waiting and invisible and resourceful and neighbor.

The woman in the back reads the whiteboard for a long moment. She says: that one's closer.

## The evil genius chimes in:

*The evil genius:* The lists are just math. Math can't be biased.

*The answer:* The math measures distances in text people wrote. If people wrote unkind associations the math reproduces them faithfully. The math isn't biased by itself. The math mirrors whatever it learned from. A mirror showing a distorted picture tells people something about what stands in front of it.

*The evil genius:* Searching by hopping between neighbors is sloppy. Check every point and be sure.

*The answer:* Checking every point among billions might take too long to be useful. Hopping through a web of neighbors with a few long-range links finds very close answers in a tiny fraction of the time. A search that finds a near-perfect answer instantly might serve people better than a perfect answer that arrives too late.

## Ranked in tiers:

**Tier one scores nine or ten out of ten because a person uses a word explorer to reveal dehumanizing associations and people replace them with words from lived experience:** a library workshop turns homeless from dangerous and lazy into hungry and waiting and neighbor.

**Tier two scores seven or eight out of ten because researchers use nearest-neighbor search to help people find information they need fast:** a food assistance site uses meaning search so a person typing need food tonight finds the nearest open kitchen.

**Tier three scores five or six out of ten because a person explores word neighborhoods out of curiosity and learns how AI stores meaning:** a person clicks from dog to wolf to moon and laughs at the chain.

**Tier four scores three or four out of ten because a team uses word associations without checking them for bias:** a hiring tool ranks applicants using associations that favor one group of people over another.

**Tier five scores one or two out of ten because a system uses biased associations to direct force against people:** a tool flags anyone described with words near homeless as a threat and officers remove those people from public spaces.

## Pathways:

- A person curious about how AI stores meaning can picture each word as a point in a space with many directions because nearness in that space stands for similarity in meaning.
- A person who sees percentages beside related words can remember that softmax turns closeness scores into shares that add up to one hundred because the same formula picks each next word when a language model writes.
- A person building a search system can connect each stored item to its nearest neighbors and a few distant ones and search by hopping because the hops find close matches among billions of items fast.
- A person studying memory can compare the hop from word to word with spreading activation in the human mind because both might store meaning as connected geometry rather than as a list.
- A person using a word explorer can click words that describe groups of people and ask where the associations started because the lists mirror how people have written about each group.

## Closing image:

In a community room after the workshop a whiteboard holds two columns of words in different handwriting (on the left a printed list from a screen reading shelter and street and dangerous and on the right words in blue marker reading hungry and cold and waiting and neighbor) while a laptop on a folding table shows a word explorer with the cursor blinking beside a chain of clicked words that runs dog then wolf then moon then tide.
