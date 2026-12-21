# What the compression throws away

**Emotional energy:** A grin at the picture of a hiker in the dark feeling for the ground and stepping downhill until every direction goes uphill and the hiker believes the bottom has been reached while a deeper valley sits one ridge over and then a quieter turn at Gemini's claim that a twelve-line poem about a chip must throw away the noise and keep the skeleton because compression keeps some things and drops others and the same compression that reveals a chip's central bottleneck also turns a whole human being into two words like lazy bum and the words keep the skeleton of somebody's fear and throw away the person.

This page reacts to the Gemini Neon document called Poetry as Data Compression which explores poems as compression under strict constraints and metaphors as jumps across the space of ideas that help a search escape a poor solution. The deep dive here follows Gemini's point about compression and asks what compression keeps and what it throws away in chips and in poems and in the words people use for one another.

## The unhinged reaction:

Gemini gave poems and music a plain data description. Music is structured time-series data: frequencies and phase and harmonics and rhythm (a clock in a chip beats with rhythm too) and tension and resolution. A poem is extreme lossy compression under strict structural rules: meter and rhyme and cadence and metaphor force a large amount of meaning into a small number of words.

Then Gemini drew the mountain range in the dark. A search for the best chip design feels the ground around its feet and steps downhill. Eventually every nearby direction goes uphill and the search stops in a valley that might not be the deepest. Mathematicians escape by shaking the system: jumping out of the valley to land somewhere new and check whether a deeper valley exists.

Gemini's best image might be the metaphor as a wormhole. Chip words like transistor and latency and cache sit clustered together in one neighborhood of a language model's space of meaning. Words about music and weather and emotion sit far away. A poem about a chip forces the search to jump across that space and ask strange questions: what is the rhythm of this data bus? Where does the harmony turn into dissonance? What is the tide of this thermal cycle?

And Gemini's last point might be the sharpest: a twelve-line poem or a thirty-second melody can't hold the edge cases of a four-hundred-page specification. The compression forces the poem to keep the core rhythm and the main tension and the central bottleneck.

Two gentle push-backs follow.

**On getting trapped almost every time:** Gemini wrote that step-by-step downhill search gets trapped nearly every time in a poor valley. People who study searches through spaces with very many dimensions have found something surprising: in spaces with thousands or millions of dimensions most flat spots turn out to be saddle points (places where some directions go down and others go up) rather than true valleys. A search can often slide out of a saddle along a downhill direction. Poor valleys do trap searches sometimes. The picture of the lone hiker in the dark might fit low-dimensional problems better than the giant spaces modern machine learning explores.

**On compression keeping the skeleton:** Gemini wrote that compression forces a mind to drop the noise and keep the skeleton. Compression drops whatever the compressor judges least important. Sometimes the compressor judges wrong. A chip might work perfectly in its main rhythm and fail because of one rare edge case buried on page three hundred and twelve of the specification. A poem that captures the main rhythm might throw away the exact detail that causes the failure. The skeleton helps a mind see the shape. The full specification catches the bug.

## The deep dive: what compression keeps and drops:

Every compression keeps something and drops something.

A summary of a book keeps the plot and drops most of the sentences. A photograph saved at low quality keeps the shapes and drops fine detail. A map keeps roads and drops the trees along them. A poem about a chip keeps a rhythm and a tension and drops thousands of specifications.

The usefulness of a compression depends on whether it keeps what matters for the task in front of the reader. A road map that drops the trees works for driving. A road map that drops a bridge closure fails the driver who needed to know.

## The compression of a person:

People compress each other all the time.

A stranger sees a man holding a sign outside a grocery store and compresses him to two words: lazy bum. The compression keeps the sign and the unwashed jacket and the stranger's fear. The compression drops everything else: the man's name and the job he lost when the warehouse closed and the daughter he calls every Sunday and the shelter that turned him away because the beds were full and the knee injury that keeps him from standing at a register all day.

A word like that works like a lossy compression of a human being. The compressor (the stranger) chose what to keep based on what the stranger already believed. The compression kept the stranger's fear and threw away the person.

The danger grows when compressed labels drive decisions with force behind them. A city council member who compresses everyone sleeping outside into the word vagrant might vote for a law that lets officers cuff and jail people for sleeping on benches. The compression dropped every detail that might have led to a vote for more shelter beds instead.

## Decompression: asking for the details back:

A compression can be reversed partly by asking for what was dropped.

A person who catches themselves thinking lazy bum might ask: what's his name? What happened before today? What does he need tonight? Each question restores a detail the compression threw away. A person restored to full resolution looks less like a type and more like a neighbor.

The same move helps with chips. An engineer who understands the chip's main rhythm from a poem might then return to the full specification and ask: where could this rhythm break? The poem points at the region to examine. The specification holds the details to check.

Compression and decompression might work best as a pair: compress to see the shape and decompress to catch what the shape hides.

## A scene with a twelve-line poem:

A chip team has argued for two weeks about why a processor occasionally freezes under heavy loads. The specification runs four hundred pages. Nobody can hold all of it at once.

At a Friday meeting the lead engineer asks everyone to write a twelve-line poem describing how the chip behaves under load. A few people groan. They write anyway.

One poem reads in part:

the cores race forward like runners
the memory gate opens once per beat
when everyone arrives at the same gate
someone waits
and the waiting spreads like a jam on a highway

The team reads it aloud. Someone says: the memory gate. Everyone arriving at once. The poem compressed the freeze into a single picture: a gate that can't serve everyone who arrives in the same beat.

They open the specification to the memory controller section. On page three hundred and twelve they find a rule about how the controller handles requests that arrive in the same clock cycle. The rule allows a rare deadlock when four requests arrive together under one specific condition.

The poem pointed at the gate. The specification revealed the exact flaw. Neither alone found the bug in two weeks. Together they found it in an afternoon.

## The evil genius chimes in:

*The evil genius:* Labels are efficient. Nobody has time to learn every homeless person's story.

*The answer:* Labels save time and drop the details that might lead to a better decision. A person doesn't need to learn every story to ask one question before voting or acting: what might this label be hiding? The question costs seconds and might prevent a law that cages people for sleeping.

*The evil genius:* Poems are too vague to fix real chips.

*The answer:* A poem pointed a team at the memory gate after two weeks of arguing. The specification found the exact flaw once the poem narrowed the search. Vague compression and precise detail worked together.

## Ranked in tiers:

**Tier one scores nine or ten out of ten because a person compresses to see the shape and then decompresses to restore the details before acting and the action meets people's needs:** a council member who hears vagrant asks for names and stories and votes for more shelter beds.

**Tier two scores seven or eight out of ten because a team pairs a compressed picture with the full detail to solve a problem:** a chip team's poem points at a memory gate and the specification reveals the exact flaw.

**Tier three scores five or six out of ten because a person uses a compression and notices what it might hide:** a person thinks lazy bum and then wonders what happened before today.

**Tier four scores three or four out of ten because a person acts on a compressed label without asking what it dropped:** a person walks past a man with a sign and tells a friend that people like him should get jobs.

**Tier five scores one or two out of ten because people with power use compressed labels to justify force against people:** a city council passes a law calling people who sleep outside vagrants and officers cuff and jail them for sleeping on benches.

## Pathways:

- A person stuck on a complex system can compress the system into a short poem or a melody because the compression might reveal the main shape hiding under hundreds of pages.
- A person who finds a promising shape in a compression can return to the full details because the flaw might live in an edge case the compression dropped.
- A person who catches themselves compressing a human being into a label can ask for the dropped details (a name and a history and a need) because the decompressed person looks like a neighbor.
- A person voting on a law that uses a label for a group of people can ask what the label hides because the dropped details might change the vote.
- A person who explores a search space with very many dimensions can remember that many flat spots are saddles with a way down because the picture of a trapped hiker might discourage searches that could keep going.

## Closing image:

On a conference room whiteboard five lines of a poem about runners and a memory gate sit circled in blue marker beside an open binder flagged at page three hundred and twelve while across town on a sidewalk outside a grocery store a man holding a cardboard sign looks up as a passerby stops and asks him his name.
