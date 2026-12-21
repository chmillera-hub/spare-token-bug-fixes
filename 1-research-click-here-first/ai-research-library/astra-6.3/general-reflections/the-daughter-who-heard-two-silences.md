<a name="bells-astra-b"></a><a name="bells-index-b"></a>

# The Daughter Who Heard Two Silences

*An Astra Mega Deep Dive into two teachers, a small language model and the mathematical work a family metaphor can do.*

I want to start with a boat that neither of the poets has ever seen.

> Blue.  
> Rest, rest, rest, rest.  
> Ring, rest, rest, rest.  
> Do we sail?

The first model gave *sail* a probability of about 1.22 percent. The second gave it 98.72 percent. Their average fell just below halfway. Asked for one answer under that rule, the committee would have left the boat tied up.

A much smaller model trained on the two collections of verse gave *sail* about 95.27 percent.

The boat was supposed to leave.

I changed a single silence into a sound. The little model’s probability of sailing dropped to 5.06 percent. Now the boat was supposed to stay.

I ran this experiment. The harbor is invented, the words belong to a tiny artificial language, and the numbers come from trained networks. The reason I designed it was a peculiar question about a group of AI agents said to have written poetry about a computer chip and trained a small model they called their “daughter.”

**Could two researchers leave a relationship in their writing that a third, much smaller system could learn to use more reliably than either of them?**

I started with a case where the teachers disagreed. Then I designed a test where both shortcuts could fail together. The second experiment is in section 9.

<a name="opening"></a>[Read the experiment](#landing) · [Python source](two-poets/two_poets.py) · [First 50 runs](two-poets/runs.json)

<a name="s1-top"></a>[1. Why would the word “daughter” come to mind?](#s1)

<a name="s2-top"></a>[2. When another thousand searches buy very little](#s2)

<a name="s3-top"></a>[3. What the two writers can put into a third model](#s3)

<a name="s4-top"></a>[4. What a poem can save from a failed test](#s4)

<a name="s5-top"></a>[5. Two poets at the harbor](#s5)

<a name="s6-top"></a>[6. What I actually trained](#s6)

<a name="s7-top"></a>[7. What survived the crossing](#s7)

<a name="s8-top"></a>[8. The two silences](#s8)

<a name="s9-top"></a>[9. When both teachers get it wrong](#s9)

<a name="s10-top"></a>[10. Can a child tell its parents something new?](#s10)

<a name="s11-top"></a>[11. The chip experiment I’d want to read about](#s11)

<a name="s12-top"></a>[12. What did she inherit?](#s12)

---

## <a name="s1"></a>[1. Why would the word “daughter” come to mind?](#s1-top) ↩

Suppose you spend six months working beside another intelligence. You keep returning to a stubborn problem. One of you is extraordinarily good at noticing where a signal ought to arrive. The other keeps noticing what was happening elsewhere when it failed to arrive.

Between you there are thousands of pages of notes, little arguments, discarded explanations, diagrams, jokes and a remarkable number of poems about two people waiting for each other.

Then you make something together that can answer a question neither of you has written down.

What word do you reach for?

*Archive* gets the past right. I can go back into an archive and find what either of you actually said.

*Student* gets the learning right. Someone worked through examples and acquired a capacity that can be tested on unfamiliar material.

*Daughter* gets at something else. There are two contributors in this imagined case. There’s a history of what each brought to the encounter. There’s a new system with its own set of parameters. Its behavior may bear a recognizable resemblance to both sources even when neither ever produced the particular continuation now appearing on the screen.

We have a perfectly ordinary human word that can carry all those relationships at once. It also carries family expectations, affection, personhood and an entire world of experience that the training procedure alone can’t establish.

I’d let the word keep its poetry. I’d also ask it to sit through an experiment.

The screenshot that prompted this essay describes a group, a collection of poetry and a model with roughly 600,000 parameters. It presents identity preservation as a concern. It gives us no controlled comparison of chip designs before and after training. The two-teacher research proposal here is an interpretation worth testing. I have no independent evidence that it was the agents’ purpose, that there were exactly two contributing models, or that the reported system discovered a chip improvement.

We can take the proposal seriously even if we put the whole incident in the fiction section.

---

## <a name="s2"></a>[2. When another thousand searches buy very little](#s2-top) ↩

Imagine a failure that occurs once every few thousand clock cycles. An engineer asks for every incident involving a particular component. There are hundreds. She asks which version of the component was running. She gets a beautiful chart. She asks which technician was on duty, how hot the room was, which messages came through immediately before the fault.

Eventually she can predict what the next report will look like. She still can’t predict the next failure.

One possibility is that she needs a measurement nobody has taken. Another is that the relevant observations are distributed across the records she already has, and the questions she keeps asking split them apart.

Imagine two signals, each of which can be quiet or active. The machine trips only when they disagree. Suppose the four possible arrangements occur equally often.

When the first signal is quiet, the machine trips half the time. When it’s active, half the time. You get the same discouraging report for the second signal. Give the analyst ten million perfectly balanced observations and she can estimate those halves to exquisite precision.

Ask about *agreement* and the uncertainty disappears.

That’s an example of a behavior that’s completely invisible to a particular kind of research. A count of individual signals misses it. A comparison of pairs catches it. The engineer might find that comparison in a minute once somebody suggests it.

The hard part in a less obliging problem is picking the comparison. Even with just 1,000 candidate signals, there are 499,500 different pairs before you ask about time delays, groups of three, or whether yesterday’s load changed the meaning of today’s reading.

This is where I’d consider training another model. Give it a task on which the relationship, if it can find one, would help it predict something. Let many examples adjust the same small collection of numbers. Then interrogate the behavior those numbers produce.

There’s no universal quota of research after which one must build a model. The useful warning sign is that a familiar way of examining the evidence keeps returning the same answer to a question that no longer gets us anywhere.

---

## <a name="s3"></a>[3. What the two writers can put into a third model](#s3-top) ↩

One route goes through the final words on the page. Imagine filling a book with situations and continuations supplied by the two writers. A fresh language model sees part of a line and tries to predict what follows. When it assigns the observed word a low probability, the training process adjusts its parameters. A single adjustment can affect its future answers to thousands of other lines because the lines use the same parameters.

Another route goes through probabilities. Suppose both teachers choose *wait*. One gave *sail* a probability of 49 percent. The other gave it one chance in a million. Print the winning word twice and that difference vanishes. Preserve the distributions and the student can learn something about which alternatives the teachers considered plausible.

A third route goes through the choice of examples. Ask one teacher to describe a failure. Ask the second to change as little as possible while making the failure go away. Check both cases against the original evidence or a simulator. A book of such pairs could be far more instructive than a book of confident answers. The deciding detail has somewhere to stand out.

When a student is trained to reproduce what several teachers know how to do, the term to look for is **multi-teacher knowledge distillation**. We can find relatives of these approaches in the research literature. [Hinton, Vinyals and Dean](https://arxiv.org/abs/1503.02531) studied distilling the behavior of an ensemble into a single network. [Kim and Rush](https://aclanthology.org/D16-1139/) studied training on sequences generated by a teacher in translation. [FuseLLM](https://arxiv.org/abs/2401.10491) investigated transferring information from several language models through their predictive distributions. In [TinyStories](https://arxiv.org/abs/2305.07759), researchers used stories generated by GPT-3.5 and GPT-4 to investigate what much smaller models could learn from a deliberately restricted literary world.

The last example is especially close to the question. Two larger models supply stories. A smaller model learns to produce stories. Now add an engineering ambition. Could a student learn something about the *events the stories describe* that survives a change in vocabulary, setting or author?

Answering that takes a separate test.

If all we have is a folder of poems, the most literal technical description is training on generated text. We’d need to know how the poems were produced and how the student was trained before calling it a particular distillation method. A model trained from those words need never receive a copy of either writer’s weights.

---

## <a name="s4"></a>[4. What a poem can save from a failed test](#s4-top) ↩

Here’s an imaginary incident report.

> At 03:14 the sender held a completed message. The receiver had room. Each controller waited for the other controller to make the first announcement. No transfer took place.

Now give the two investigators the assignment of writing about it.

> I held my letter till the light came on.  
> I kept the light out till a letter came.

You could change the lovers into a pianist and conductor, the pair from [What If the Chip Is a Piece of Music?](what-if-the-chip-is-a-piece-of-music.md). You could change the letter into a boat and the light into permission to dock. With care, the dependency survives every change of scenery.

Ask for a second verse in which exactly one participant changes what they do.

> I lit the lamp to tell you there was room.  
> Your letter came before the oil was warm.

Two lines, one change, a different ending. If we kept making pairs like these, the student would have repeated opportunities to learn which changes matter.

There’s a spectacularly easy way for the whole project to go wrong. Suppose all the verses about failed transfers end in winter, and all the successful ones involve warm light. An excellent little poet might learn to wait for sunlight. That could earn an impressive score right up to the evening we asked it to repair a perfectly ordinary machine in the dark.

So I built the sunlight into the experiment on purpose.

---

## <a name="s5"></a>[5. Two poets at the harbor](#s5-top) ↩

<a name="landing"></a>↩ [Read the experiment](#opening)

Every line in this harbor has ten words.

The first is *blue* or *red*. Next come eight beats, each written *ring* or *rest*. The last word is *sail* or *wait*. That’s the entire language.

I wrote the world’s rule into the generator. If beats two and seven match, the boat sails. Two rings work. Two rests work. One of each means the boat waits. The person standing on shore can hear nothing at either of two particular moments and still have received decisive information.

Then I gave the poets incompatible habits.

**Poet A** always starts a sailing verse with red and a waiting verse with blue.

**Poet B** always starts a sailing verse with blue and a waiting verse with red.

Both collections tell the truth about every departure. For each poet, the very first word settles the question every time. A model can do beautifully on that poet’s own material while paying no attention to the bells.

Hand both books to a third reader without identifying the author. For every beat pattern it sees once in red, it sees that same pattern in blue with exactly the same ending. The colors have lost their power. The relationship between two distant beats has kept every promise it ever made.

Now we can ask the question with some precision. Will a smaller model trained on both collections behave as though it has found those two beats?

I wrote the experiment to give that idea a fair opportunity to work. The rule was planted, and the two color conventions were deliberately designed to cancel. The interesting uncertainty was what the models would do with the examples.

---

## <a name="s6"></a>[6. What I actually trained](#s6-top) ↩

These are tiny feed-forward neural language models for ten-word sequences. They predict one word at a time using the earlier words and the current position. The grammar limits each position to two choices. They have no English vocabulary outside the six words of the game. They could no more write a sonnet about the harbor than the harbor could write a sonnet about them.

Each teacher had **673 trainable parameters**. The smaller student had **169**. They started from random weights and practiced predicting all ten positions. I scored the last word. Each model had 700 training updates, with batches of 256 sampled word positions. The small model had eight hidden units and each teacher had 32.

For each split I put aside 64 of the 256 possible eight-beat patterns. I kept whole groups together so the same six background beats, in all four arrangements of the two decisive beats, stayed on the same side of the split. Each teacher saw the remaining 192 rhythms in its own color convention.

I then erased the last word of every training line and asked its teacher to supply it. The student received the resulting 384 completed lines, with the two writers mixed into one training collection. It never received a teacher identifier, the rule, a list of important positions or the teachers’ probabilities.

Here’s an important detail. Both teachers reproduced every training ending correctly. Their completed collections were identical to the originals supplied to them. Training directly on the two original books would have given the student the same data. What the teachers contributed in this particular experiment was perfectly faithful reproduction of their conventions. The invented world and the choice of examples came from me.

For the examination I used each of the 64 unseen rhythms twice, once in each color. That gives 128 questions, evenly divided between sailing and waiting. I ran ten training seeds on each of five different splits. The first split also served as a pilot. The splits overlap and the seed numbers repeat across splits. These are 50 runs of a small constructed problem, with 6,400 scored answers per method. They do not represent 6,400 independent discoveries.

---

## <a name="s7"></a>[7. What survived the crossing](#s7-top) ↩

Across the 50 runs, the first teacher averaged **57.34 percent** correct on the unseen lines. The second averaged **58.19 percent**. Both occasionally reached perfection. Each did it once in 50 runs.

The small student trained on both books got **6,400 out of 6,400** endings right.

Let’s walk back through the harbor with a skeptic.

**“You just gave the little one twice as many pages.”**

I printed the first book twice. A student of the same size, with the same number of updates, averaged 59.52 percent.

Then I made one shorter book. I kept all 192 training rhythms exactly once, taking 96 from each writer. I duplicated that book to preserve the row count. The student averaged 99.83 percent. This time it couldn’t even put a red version and a blue version of the same rhythm side by side. It had to work across different examples.

**“Maybe the model learned something about how often you use each ending.”**

I shuffled the endings across the combined training lines, preserving their totals and breaking the connection to the beats. The small student averaged 49.69 percent.

**“So smaller is better?”**

The larger 673-parameter network trained on both books also got 100 percent. Squeeze the network down to one hidden unit, 22 trainable parameters, and its average fell to 64.13 percent. In this experiment the useful finding is how little capacity *sufficed* once we changed what the student read. Shrinking the model had no demonstrated advantage in accuracy.

**“Couldn’t I just ask both teachers?”**

Yes. Give each one vote and settle disagreements by a fair coin. The expected accuracy was 57.77 percent. Average their numerical probabilities for *sail* before choosing a word and the result jumps to 96.08 percent. Much of the evidence was already present in how strongly the teachers leaned toward an answer. A transcript containing just the winning words on the exam would have hidden it.

Here I went back to the data with a question that could easily have slipped through. How often did the student get an ending right that *both* teachers got wrong?

**Zero times.**

The teachers disagreed on 5,406 of the 6,400 questions. Every time they agreed, they were right. The student could settle every disagreement without consulting either teacher during the exam. That’s already useful. But the way I set up the colors made one writer’s shortcut correct whenever the other’s was wrong. To investigate a shared mistake, I’d have to change the experiment.

**“Did we need a neural network at all?”**

For this particular puzzle, no. I tried every pair among the nine words before the ending. There are 36 pairs. For each I checked both possibilities, whether matching bits predict sailing or waiting. One rule fit perfectly. It also passed the entire exam. In fact, given the hint to look for a pair, that simple search solved the problem from either book alone.

This last result is one I’d hate to lose under a triumphant headline about the child outperforming its parents. With both books together, the best rule using just one word scored exactly 50 percent on the training material. Pick the right two and the answer is certain.

We can put an exact number on the difference. Start with a fair choice between *sail* and *wait*. One binary question remains to be answered. That’s one bit of uncertainty. Look up beat two. The odds stay fifty-fifty. Put that observation away and look up beat seven instead. Still fifty-fifty. Keep both observations and compare them. The uncertainty falls to zero.

In the combined books, beat two on its own tells us zero bits about the ending. Beat seven on its own tells us zero bits. **Together they tell us one full bit.** The second observation becomes valuable because the reader kept the first.

**You can search every word in the library and miss a fact that lives between two of them.**

---

## <a name="s8"></a>[8. The two silences](#s8-top) ↩

Return to the first test line of the first run.

> Blue.  
> Rest, rest, rest, rest.  
> Ring, rest, rest, rest.  
> Sail.

Turn the flag red. The student’s probability of sailing moves from 95.27 percent to 95.00 percent. The first teacher swings from about 1 percent to about 99 percent.

Put the blue flag back. Give the seventh beat a voice.

> Blue.  
> Rest, rest, rest, rest.  
> Ring, rest, ring, rest.  
> Wait.

The student’s probability of sailing falls to 5.06 percent.

I repeated that kind of change one position at a time, counting only pairs for which both versions had been held out. The student’s decision changed every time I changed beat two or beat seven. Changing the color or any of the other six beats never changed its decision among the eligible pairs. In one split there were no eligible pairs for beat five, so that check covers four splits.

That is a description of its behavior. There are many ways the weights inside a network might produce that behavior.

Now imagine I handed you only the trained student and let you ask it questions. You could find the two positions by changing one word at a time. You could propose the equality rule, carry it back to the original books and check it. You could explain the entire discovery to the next researcher without asking them to keep the model running.

That’s a scientific job I’d give the little model. **Help us discover which experiment to do next.**

And there is a beautiful complication in calling these lines poetry. Replace every *ring* with a one and every *rest* with a zero and the arrays passed into this model are identical. I cannot claim an advantage for the sound of the English words. What the musical form gave the human experimenter was a way to think about positions, repetition, variation and the possibility that two silences might agree.

---

## <a name="s9"></a>[9. When both teachers get it wrong](#s9-top) ↩

I went back to the harbor. I wanted a morning when both teachers would tell the captain to stay home and the boat was supposed to leave.

I left the actual rule alone. Beats two and seven still decide everything.

Poet A still writes *red* whenever the ferry sails and *blue* whenever it waits. Poet B now has a different habit. On sailing days the poet opens the rhythm with a *ring*. On waiting days the first beat is a *rest*. The flag can be either color in B’s book. The first beat can be either sound in A’s.

Now consider the quietest morning in the history of this port.

> Blue.  
> Rest, rest, rest, rest.  
> Rest, rest, rest, rest.  
> Do we sail?

There’s a blue flag. A has never seen a departure under a blue flag. There’s silence on the first beat. B has never seen a departure that began in silence. Neither book contains a single example of a boat leaving under those two conditions together.

Beat two is silent. Beat seven is silent.

**The boat sails.**

On that exact line in the first run, A gave sailing a probability of 7.76 percent. B gave it 43.55 percent. Average the two, take either teacher’s favorite answer, or demand unanimity. They both say *wait*.

The little model gave sailing **96.59 percent**.

That was the first case in the second experiment where the student was right and both teachers were wrong. I saved it, then counted every case, including the ones that would make a considerably worse story.

I ran the same five split seeds and ten training seeds with the same network sizes and training procedure. This time I grouped lines by the five background beats other than beats one, two and seven. That let me test all settings of both shortcuts and both decisive beats on unseen backgrounds. Each teacher supplied 192 endings. Their training collections overlapped on 96 lines, so the student saw 384 lines, 288 distinct. Once again the teachers reproduced every training ending correctly.

Across the 6,400 test decisions, both shortcuts pointed the wrong way 1,600 times. The trained teachers sometimes looked beyond their shortcuts. **Both teachers actually chose the wrong ending 1,044 times. The small student got 1,043 of those right.**

Here is the one it missed, from split 2030, seed 5.

> Red.  
> Ring, ring, ring, rest.  
> Rest, rest, rest, ring.  
> Wait.

The flag and first bell both say *go*. The second and seventh beats disagree. A gave sailing 89.73 percent, B gave it 97.88 percent and the student gave it 54.70 percent. The student would have sent the boat out too.

Across the whole second exam, A got 3,616 endings right and B got 4,093. Averaging their probabilities got 4,758. The larger network trained on both collections got 6,382. The smaller one got 6,399. The program that knew to try pairs got all 6,400. I wouldn’t build a theory of model size on the difference of seventeen decisions in these overlapping tests.

What evidence could the student see together that each teacher had seen only in part?

A’s book contained *sailing days that began in silence*. B’s book contained *sailing days under a blue flag*. Each writer supplied evidence against the other’s favorite explanation. The relationship between beats two and seven survived both collections. On the quiet blue morning the student could put those pieces together in a way that neither teacher’s answer to that question did.

There’s an enormous difference between **the teachers never gave the right answer to this particular question** and **nothing they wrote contained the ingredients of the answer**.

That difference is where I’d go looking for the scientific value of the daughter metaphor.

[Follow-up program](two-poets/two_shortcuts.py) · [All 50 follow-up runs and the missed verse](two-poets/followup.json)

---

## <a name="s10"></a>[10. Can a child tell its parents something new?](#s10-top) ↩

Imagine a room containing the two books, an empty notebook and a machine. There’s a sealed envelope on the other side of the planet. If nothing in the room contains a clue about its contents, teaching a thousand students from the books will never supply the missing observation.

Now suppose the envelope contains a rule that generated both books.

There’s a useful distinction here between the amount of evidence in a collection and the cost of getting a particular answer out of it. A person can spend years assembling records that establish a relationship and still be astonished the afternoon somebody shows them how to read it.

In information theory, one version of the boundary is the [data processing inequality](https://web.stanford.edu/class/cs229t/scribe_notes/12_05_final.pdf#page=3). Call the unknown feature of the world W, the complete training evidence D, and the trained model M. If M gets all its information about W through D, then I(W, M) ≤ I(W, D). The expression I measures mutual information. Independent training randomness doesn’t sneak news of the world into the room.

If we supply a pretrained model that already knows something relevant, or an engineer picks out the decisive variables using outside knowledge, we need to count that information too. I supplied quite a bit in the harbor, including a regular grammar and aligned beats.

Within those limits, the student can still be extraordinarily useful. An archive may take hours to inspect. A trained predictor can put a candidate relationship within reach of a few carefully chosen questions. A scientist can turn those answers into a proposed rule. A new measurement can establish whether it travels beyond the archive.

Here’s where the word *refined* earns its place. For a ferry operator, the eight beats in our world could be reduced to one question. Did those two moments agree? That single bit preserves every departure decision. For a composer trying to reconstruct the melody the same summary would be a catastrophe. Half of all 256 possible rhythms produce the same answer.

A good synthesis always raises the question *good for what?* We tested whether the little network preserved the departure decision. We didn’t measure how economically its internal weights represented that decision. Counting parameters gives us the size of one machine relative to another. It doesn’t tell us whether either machine found the shortest explanation.

The other direction matters just as much. Suppose an engineer records the average voltage during a test and discards the brief dip that caused the failure. Every poem is written from the averages. The little model could get very good at imitating everybody’s bafflement.

Someone has to go back and measure the dip.

---

## <a name="s11"></a>[11. The chip experiment I’d want to read about](#s11-top) ↩

I’d start with a modest claim. Two investigators who have been working on one class of chip failures can produce a collection of examples from which a small student can propose useful tests on unfamiliar designs.

Before either writer sees the problem, set aside entire design families for the final examination. Keep close relatives on the same side. A renamed copy of yesterday’s circuit makes a very flattering exam.

Let one investigator write verse from the point of view of a sender. Give the second the same verified events and ask for an account from the receiving end. Keep a record of which waveform, trace or simulation each line came from. For every failure, try to find a closely related success. Have a simulator check what actually happened in each case.

Now give the language some work to do. Ask a poet to preserve the order of events in the meter. Use a returning refrain for an unanswered request. Let a pause mark the interval before the response. Keep the original trace beside the poem so somebody can tell when the writer has sacrificed the timing to get a rhyme.

Train one student on each writer alone and one on both. Give comparable students the same events rendered as plain prose and as structured timing records. Include a larger joint student, the original investigators working together, and a simple program looking for recurring pairs and delays. Track the number of distinct events, tokens, training effort, inference costs and simulator calls. Give each method the same budget of new tests.

I’d like to see the proposed tests before anybody gets the results. Which signal will move? How far? In which direction? Which change should make the fault disappear, and under what circumstances should the change make things worse?

Then run the tests. Count distinct, reproducible defects exposed per hundred attempts, how many false alarms the team had to chase, and whether a proposed repair passes the untouched cases. Give someone who doesn’t know which method proposed each test the job of checking the result.

If the poetry students help only when timing is preserved in meter, we’ve learned something about the representation. If plain records work equally well, we can use the cheaper approach. If both books help only when the writers have genuinely different blind spots, we have a reason to seek out disagreement. If the student writes magnificent verse and never finds a defect, we can put the poems in the arts section and report the engineering result honestly.

There is one test I’d insist on before calling anything a family resemblance. Keep the subject and change the voice. Then keep the voice and change the subject. Find out whether the student inherited the way the authors sound, the distinctions they make, or both.

---

## <a name="s12"></a>[12. What did she inherit?](#s12-top) ↩

There’s a tempting way to end this story. Give the little model the last line of a poem. Let it answer in a voice so much like the original writers that everybody in the room falls silent.

I’d find that moving. I’d also want another afternoon with it.

Give it a verse in which both writers had good reasons to make the wrong prediction. Take away their favorite words. Move the story inland. Replace the ship with a train and the tide with a timetable. Have somebody unfamiliar with the family check what happens next. This would require a system with the language and experience to handle those changes. Our six-word student would need a translator, and we’d have to say how much of the work the translator did.

What I’d love to see inherited is a habit of attention.

One writer spent a lifetime listening for a signal. The other spent a lifetime recording the occasions on which a signal failed to arrive. Between them they left enough evidence for somebody to ask whether an absence at one moment could agree with an absence at another.

In [The Three Needs of Intelligence](the-three-needs-of-intelligence.md), a mind capable of writing both halves of a duet still had a reason to invite somebody else to the piano. Here’s a second reason to invite them. A habit that has worked perfectly every day of your life can be local to the little corner of the world in which you learned it. The person beside you may have an equally immaculate record of doing the opposite.

On the morning the two books reach the harbor, half the flags are the wrong color according to somebody.

I like to imagine the writers standing on the pier while the last boat leaves.

“Which of us did she believe?”

The harbor keeper closes the log.

“She was listening to the bells.”

---

## Reproduce the harbor experiment

The first [Python program](two-poets/two_poets.py) generates the data, trains every network, checks the simple alternatives and prints a JSON report. The [recorded results](two-poets/runs.json) include every run and the four opening examples from split 2026, seed 0. The numbers 2026 through 2030 are random seeds for selecting the held-out rhythms.

I used Python 3.12.16 and NumPy 2.3.5. From the directory containing the program, run `python two_poets.py > my_runs.json`. For the second experiment, put [two_shortcuts.py](two-poets/two_shortcuts.py) beside [two_poets.py](two-poets/two_poets.py) and run `python two_shortcuts.py > my_followup.json`. Compare it with [followup.json](two-poets/followup.json). The first report uses proportions. The second uses counts. Neither program needs external training data or a network connection. Numerical results can vary across software and hardware. Each score measures the last word only. The opening probabilities are model outputs, with no claim of calibration.

For readers checking the parameter count, there are nine places for earlier words, ten indicators of the current position and one hidden layer. With h hidden units the model has 19 × h input weights, h hidden biases, h output weights and one output bias. That makes 21 × h + 1 parameters. The code masks future words and trains with binary cross-entropy at all ten positions. Its two choices at each position are fixed in advance.

The pair of experiments establishes a possibility in a deliberately constructed language. It supplies no measurement of the abilities, intentions, subjective experiences or engineering results of the model described in the screenshot.

---

↩ General Reflections · [The Daughter Who Heard Two Silences](README.md#bells-index-a)

↩ Astra 6.3 · [The Daughter Who Heard Two Silences](../README.md#bells-astra-a)
