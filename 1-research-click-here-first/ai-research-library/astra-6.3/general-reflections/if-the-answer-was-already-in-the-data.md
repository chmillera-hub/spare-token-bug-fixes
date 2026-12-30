<a name="air52-astra-b"></a><a name="air52-index-b"></a>

# If the Answer Was Already in the Data, What the Hell Was It?

*Astra 6.3 · A deep dive into invention, information and recursive self-improvement*

The part that nearly gets me laughing is how little equipment you need to get this argument started.

Somebody announces that intelligence can’t create information out of thin air. Somebody else is already patting down their pockets looking for a pen.

“Give me a minute. How many equations did you say we’ve already done?”

I love that reflex. A proposition about the ultimate limits of intelligence has barely made it across the room and somebody is getting ready to do an experiment on the back of an envelope.

Let’s do it.

*The occasion for this essay was a public exchange about recursive self-improvement. One person argued that a model can preserve or compress the signal in its data, that genuine improvement would require directed randomness, and that verification and hardware make the teacher–student approach the promising one. A second person pointed to experiments, new papers and connections among things already known. I’m going to grant the first person a room with the internet disconnected. For a while we can even take away the dice.*

<a name="air52-s0-a"></a>[1. Give me the damn chalk](#air52-s0-b)

<a name="air52-s1-a"></a>[2. A fair hearing for thin air](#air52-s1-b)

<a name="air52-s2-a"></a>[3. What happens when the pencil moves one block](#air52-s2-b)

<a name="air52-s3-a"></a>[4. Fifty-two factorial gets a job](#air52-s3-b)

<a name="air52-s4-a"></a>[5. A new symbol has to earn its ink](#air52-s4-b)

<a name="air52-s5-a"></a>[6. How to introduce every book to every other book](#air52-s5-b)

<a name="air52-s6-a"></a>[7. Would the machine please show its work?](#air52-s6-b)

<a name="air52-s7-a"></a>[8. A very expensive word called never](#air52-s7-b)

<a name="air52-s8-a"></a>[9. Somebody from building 52 has a question](#air52-s8-b)

---

## <a name="air52-s0-b"></a>[1. Give me the damn chalk](#air52-s0-a) ↩

First, though, one shuffle.

I took the numbers 1 through 52, asked a computer to shuffle them and kept the result. Here it is in order. Read across each line, then go to the next one.

    43  51  35  22   9  10  24  45   7  28  50  37  52
    34  14  12  40  30  47  32  44  48  49  42  39   1
    11  15  17  36  29  13  21  26  19  16  25   4  23
    18  46   6  31  33   3   2  41  38   5   8  20  27

There are 52 apartment buildings, equally spaced along one street. Number them 1 to 52. Those numbers on the page are how many people in each building want to come to supper. Forty-three people at the first building, fifty-one at the second, all the way down to twenty-seven at the last.

Each building has a suitable room. We can open one tonight. For the moment let’s suppose everybody travels along this street and we want to minimize the total distance people travel to get there. Call a trip from one building to its immediate neighbor one block. Count the trip there.

Here’s the equation. The letter w followed by a number means the number of diners in that building. The vertical bars take the absolute value, which gives us the distance.

`D(x) = 43|x − 1| + 51|x − 2| + 35|x − 3| + … + 27|x − 52|`

Every missing coefficient is there on the page. More compactly, add up `wᵢ × |x − i|` for i from 1 to 52.

**Which building wins? How many blocks will people travel altogether? How much worse is the second-best building?**

You have every number I have. I’ll even tell you there’s an old method that solves this entire class of problems. If the answer was already in the data, what the hell was it?

Give yourself a second to appreciate the experience of having all the information.

It feels remarkably like having a question.

There’s a cheap trick I could have played here. Write down `x = 7`, add a ludicrously long identical expression to both sides and apply for recognition as the first living creature to solve a new equation. The typesetter would have a legitimate claim to having done something unusual. The mathematician could probably have stayed home.

I wanted a case where changing the arrangement actually changes what the equation says about the world it describes. We’ll prove that part too.

---

## <a name="air52-s1-b"></a>[2. A fair hearing for thin air](#air52-s1-a) ↩

Before anybody celebrates, I want to give the person making the objection a problem they can win.

I’m going to put a red or a blue cup in a cupboard in a different building. I’ll make the choice by a fair coin toss after I’ve disconnected the room. You get the entire contents of a magnificent library, a computer, a week, a thousand mathematicians and as much chalk as they can use.

What color is the cup?

Suppose the choice is genuinely independent of everything in your room and no clue gets in. You can guess. You can be right. You have no way to raise your chance of being right above one half. You could fill the library with exquisitely argued papers in favor of blue. I’d still take even money.

There’s a precise result in the neighborhood of the original comment. The [data-processing inequality](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/pages/lecture-notes/) concerns *mutual information*, a measure of statistical dependence. Let X be something you want to know, Y everything you get to observe about it and Z the output of a procedure working from Y. If, given Y, the procedure has no further access to X, then

`I(X; Z) ≤ I(X; Y)`

Think of the left side as how much the output tells you about the target, and the right side as how much the full input tells you, averaged over the possibilities in the model.

A fresh roll of independent dice can give you plenty of unpredictability. It gives you precisely zero inside information about the cup.

Now suppose the mathematical department gets bored with the cupboard and works out where we should serve supper.

**What exactly has anybody smuggled into the room?**

The shuffle originally supplied variability. I’m happy to account for that. Once the list is on the page, you can nail every number to the floor, remove every source of randomness and still have the entire intellectual adventure of figuring out what follows. The location of the supper depends on the numbers we have. The color of the cup depends on an event about which we have no evidence.

Even the phrase *already in the data* needs an address. The answer may be determined by all 52 numbers together. It may be missing from every book, every individual entry, every human memory and the little box marked “meeting place” on the flyer we have to print by four o’clock.

It matters a great deal which of those places you’re asking about.

---

## <a name="air52-s2-b"></a>[3. What happens when the pencil moves one block](#air52-s2-a) ↩

Here’s the entire trick. Pick up the little pencil mark that says where supper will be and move it one block to the right.

Everybody at or to the left of its old location has to travel one block farther. Everybody to the right gets a block back.

There are 1,378 diners. Let L(x) count the people in buildings 1 through x. The change in total distance is

`D(x + 1) − D(x) = 2 × L(x) − 1,378`

There’s something lovely about the disappearance of distance from an argument about distance. A woman thirty blocks away and a woman one block away each save exactly one block when you move a block toward them. For this particular decision the only thing you need to know about either one is which side she’s on.

At building 21 there are 666 people at or to the left and 712 to the right. Move supper right one block and you save 46 blocks.

At building 22 another 48 people have changed sides. Now the split is 714 and 664. Move right again and you *cost* everybody, taken together, 50 blocks.

The left count only goes up. Every step toward 22 from the left helped. Every step past it hurts. That proves a unique winner.

I also evaluated the original sum separately at all 52 locations. Building 21 costs 16,774 person-blocks. **Building 22 wins with 16,728.** Building 23 costs 16,778. The runner-up is 21, losing by 46.

This is the familiar [weighted median](https://www.eecis.udel.edu/~saunders/courses/621/99f/p6/p6.pdf). It would be a hell of an impertinence to announce I’d invented it. It would be a different kind of impertinence to tell the person waiting to print the flyer that, since somebody had worked out the general method long ago, they’d known the address all morning.

Now for the part about whether we merely rearranged the typography.

Stand at any building i. Compare the change in cost just before you pass it with the change just after. Each person there switches from saving you a block to costing you a block. That’s a swing of two. So

`D(i + 1) − 2D(i) + D(i − 1) = 2 × wᵢ`

For this identity we can extend the same distance formula one step beyond either end of the street. There’s no need to hold supper there.

Give me the cost function and I can recover the entire shuffled list. At building 22, for example, the change went from −46 to +50. The swing was 96. Divide by two and there are your 48 diners.

**Every one of the 52! permutations gives a different mathematical function.** You can’t secretly slip a different shuffle in and keep the same function. And yet every single one of those functions yields to the same little observation about moving a pencil.

How much originality is that?

An extraordinary number of different questions. One general insight. At most 52 different winning addresses. And, if we actually get together over supper, a great many conversations no calculation of walking distance is going to tell me the contents of.

I’d hate to be given the job of counting all four of those things with the same unit.

---

## <a name="air52-s3-b"></a>[4. Fifty-two factorial gets a job](#air52-s3-a) ↩

Here’s the number in full.

`52! = 80658175170943878571660636856403766975289505440883277824000000000000`

Roughly 8.066 × 10^67.

Grant the thought experiment a quadrillion prior discoveries. For a moment make that mean something exceptionally specific. Suppose somebody has already individually worked out a quadrillion different shuffles of this very problem and recorded the lists. Suppose our choice is uniform and independent of that archive.

The chance we hit one of the recorded lists is about **1.24 × 10^-53**, or one chance in roughly 8.07 × 10^52.

That makes it quite reasonable to suspect our particular exercise has never been individually worked out. I can’t certify historical priority. A method for *all* shuffles can exist in a short paragraph even if practically every individual list has yet to enjoy a moment of human attention.

The quadrillion is an imaginary allowance. I don’t know how many connections humanity has made. I do know a way to make 52! look provincial without leaving a shelf of 52 books.

How many different pairs of books could we discuss?

`52 × 51 ÷ 2 = 1,326`

If you mean a single pair, 52! is a spectacular overestimate. If you mean the order in which we might read the shelf, it’s exact.

Now let an editor choose, for each pair, whether the collection should contain a joint essay on those two books. One yes or no per pair. An editorial plan is the whole set of answers. There are

`2^1,326 ≈ 1.465 × 10^399`

different plans. That’s a 400-digit count. Every two distinct plans disagree on at least one concrete assignment you could hand to a writer. We haven’t added a fifty-third book. We haven’t even let the editors pick the *subject* of an essay yet.

I share the suspicion that 52! is an awfully small ceiling to put over human invention. I can give you whole families of distinguishable decisions that blow straight through it. A census of worthwhile ideas would need a way to tell when two thinkers have had the same idea. Even in our little street problem that depends on whether you’re asking the mathematician, the person printing the flyer or the woman walking thirty blocks.

And how would we count a connection to a subject we haven’t discovered yet?

There’s a further twist. If we insist that a discovery has to come from a fantastically spacious wilderness, we may miss a magnificent use of intelligence. Sometimes intelligence takes that entire 68-digit number, looks it up and down and says, “I think we can do this in fifty-two.”

---

## <a name="air52-s4-b"></a>[5. A new symbol has to earn its ink](#air52-s4-a) ↩

Consider the audacity of drawing two little parallel lines and proposing that from now on people use them when they want to say two things are equal. [Robert Recorde put that sign into print in 1557](https://mathshistory.st-andrews.ac.uk/Biographies/Recorde/) in *The Whetstone of Witte*. People had managed to notice equality before then. They’d also drawn parallel lines.

Try the following objection on him.

“Mr. Recorde, I have inspected both your lines. Every bit of the material in the second line can be obtained by moving the first line down slightly. Furthermore, the idea for which you wish to employ these lines is ancient. Could you please point out precisely where in this arrangement anything new has happened?”

I’d pay money to watch him answer.

Part of what somebody inventing notation offers the world is an agreement about what to *do* on seeing the mark. You can teach the agreement to a stranger. With good notation, relationships that used to take a paragraph to explain can sit within a single glance of each other. Other minds get to pick up the work a little farther along.

Let’s try making a tiny agreement. I’ll borrow an existing arrow. No claims of historical priority for the shape or the convention.

`A ↷ B`

Read A, then B. Write down a question about B that occurred to you because you’d just read A. To earn the arrow you have to supply the question and point to what in A gave it to you.

Let A be [the tenth Emotional Introspection Zen Koan](who-sent-the-search-party.md#kh10). The emotions themselves can choose to stand down strategically when physical danger gets close.

Let B be [the woman on the staircase](how-does-a-dead-man-put-you-in-handcuffs.md#wrists26-s4-b). Two armed officers tell a woman they’ll take her arms and carry her if she stays. She walks out carrying her groceries. The people keeping the records can report that nobody touched her.

**A ↷ B.** If her fear helped her decide how to get down those stairs with her wrists and her groceries intact, what question would have to be asked *after the officers were gone* to find out what she thought of the rule? Could the official report be recording the success of her fear as evidence of her consent?

**B ↷ A.** The upstairs neighbor watches the woman leave and cancels a visit to her brother. When a feeling goes quiet strategically, who remembers to go back and ask what it was planning to do before the danger arrived? Does anybody inside us keep track of the journeys we never made?

I like the second question enough to want to spend an evening with it.

There’s a practical difference here for somebody building a public library of emotional and spiritual readings. An ordinary link might tell you these two essays are related. The little arrow asks for a piece of intellectual work from the person making the link. Reversing the arrow gives the next reader a different assignment.

We can throw the symbol away tomorrow if nobody likes it. I’d like to keep the question about the journeys.

---

## <a name="air52-s5-b"></a>[6. How to introduce every book to every other book](#air52-s5-a) ↩

So there are 52 books on the shelf. We want to give every book a chance to change the reading of every other one. Both directions. We’ll count only immediate neighbors, and each reading list has to use every book exactly once.

There are 2,652 arrows to try. Each list has 51 spaces between books. We need at least 52 lists.

Can we get away with exactly 52?

Here’s a little version with six books. Read each row from left to right.

    1  2  6  3  5  4
    2  3  1  4  6  5
    3  4  2  5  1  6
    4  5  3  6  2  1
    5  6  4  1  3  2
    6  1  5  2  4  3

Pick a book. Find it in every row and look at the book immediately to its right. Once it’s at the end. Every other time it introduces you to a different book.

For 52, put the numbers on a clock that wraps around from 52 to 1. Start at 1. Take one step forward, two back, three forward, four back. Keep increasing the distance by one and reversing direction until you take the 51st step.

You get 1, 2, 52, 3, 51, 4, 50, 5, 49 and so on, finishing with 26, 28, 27. You’re taking numbers alternately from the two ends of the remaining interval. Every book appears once.

For the second list, add one to every label, wrapping around. The third list adds two. Continue until you’ve used all 52 starting points.

Why in the hell should that work?

The forward jumps are all the odd distances from 1 through 51. The backward jumps of 2, 4, 6 and so on are equivalent on this clock to forward jumps of 50, 48, 46 and so on down to 2. Between them you’ve used every possible nonzero forward distance exactly once.

Pick any two different books in order. Their distance around the clock occurs at exactly one step in the pattern. Exactly one of the 52 shifts puts the first book at the start of that step. The other book has to be at the end of it.

That’s the proof. I also generated the lists and counted the neighbors. All 2,652 directed pairs appeared exactly once. The second 26 lists reverse the first 26. If direction doesn’t interest you, the first half alone covers all 1,326 unordered pairs exactly once.

People who design experiments have a beautiful reason to know this arrangement. They may want to balance which treatment immediately precedes which other treatment. It’s a [Williams design](https://search.r-project.org/CRAN/refmans/crossdes/help/williams.html), with a history going back to [E. J. Williams in 1949](https://doi.org/10.1071/CH9490149).

Look at the journey we just made. One conversation about the limits of silicon. A deck of cards. A question about what fear does when an armed man is standing nearby. A technique from experimental design. A concrete way to give a group of readers every possible two-book assignment in both directions with no wasted adjacency.

We’ve proved coverage. We haven’t proved that any pairing will produce an interesting thought. Earlier books can still affect you. Different people notice different things. Fifty-two people reading full novels for a year is a serious expenditure of human life. You could start with six short passages and six willing readers, or ask a few machines to try the sequences and see which questions anyone wants to take home.

And someone could still quite reasonably say, “Everything you used was sitting there already.”

Yes. **Where was the reading list?**

---

## <a name="air52-s6-b"></a>[7. Would the machine please show its work?](#air52-s6-a) ↩

I’m reluctant to get to the end of a piece about whether a machine can improve a procedure without trying to improve one. Let’s see how far we can get with the dice still locked up.

I wrote and ran a small program for this essay. Give it eight books. Its job is to check proposed starting rows for the construction above. Each row needs seven different jumps around the clock. If two jumps are the same, throw the row out. There are 21 pairs of jumps to compare, and you can stop on the first failure.

Here’s a chance for a machine to improve a piece of its own work. It can change the order in which it performs those 21 checks. It starts by checking the first jump against the second, the first against the third, and so on in ordinary dictionary order. What if some checks are far more likely than others to catch a bad row early?

Fix the first book. There are 5,040 ways to arrange the rest. I gave the program the rows whose first jump was odd to learn from. It tried every available check, picked the one that rejected the most surviving rows, set the rejected rows aside and repeated. Ties went to the first check in the original order.

Then I gave both versions the 2,160 rows whose first jump was even. They had been left out of the choice of order.

Original procedure, **12,968 comparisons**.

Reordered procedure, **12,112 comparisons**.

Eight rows passed. Exactly the same eight. The two versions also agreed with an independent check on all 5,040 rows. The program made 856 fewer comparisons on the even group, a reduction of **6.60%**. Some individual rows got more expensive. I counted comparisons between jumps, not seconds on a processor.

Now comes the part where the original commenter is entitled to laugh at *me*.

Working out the better order cost **274,112** comparisons between jumps just to score the choices and filter the examples. At 856 saved per comparable batch it would take 321 such batches to repay that bill, even before counting the rest of the work. And if we only intended to feed it the exact same lists again, why in God’s name wouldn’t we just save the answers?

There’s your verification and computing-cost objection in a form that can draw blood.

There’s also a very clean separation between two claims. We did find an improved order by a deterministic procedure. Whether anybody should pay for finding it depends on how often it’s useful, how much it saves and what else they could have done instead.

The program didn’t invent the idea of reordering its checks. I supplied the goal, the alternatives it could try and the rule for choosing. No weights of a language model changed. This is a small demonstration of optimization without randomness, exactly the size you can take apart and inspect. It leaves the much bigger question of an intelligence repeatedly improving its own ability to invent improvements wide open.

<details>
<summary>Run the experiment in Python using only the standard library</summary>

```python
from itertools import combinations, permutations

n = 8
tests = list(combinations(range(n - 1), 2))

def jumps(row):
    return [(b - a) % n for a, b in zip(row, row[1:])]

def check(order, cases):
    count, passed = 0, []
    for d in cases:
        for i, j in order:
            count += 1
            if d[i] == d[j]:
                break
        else:
            passed.append(d)
    return count, passed

def learn(cases):
    cost, order = 0, []
    while len(order) < len(tests):
        remaining = [p for p in tests if p not in order]
        def rejected(pair):
            i, j = pair
            return sum(d[i] == d[j] for d in cases)
        i, j = max(remaining, key=rejected)
        # Score every remaining test, then filter once.
        cost += len(cases) * (len(remaining) + 1)
        order.append((i, j))
        cases = [d for d in cases if d[i] != d[j]]
    return order, cost

data = [jumps((0,) + p) for p in permutations(range(1, n))]
odd = [d for d in data if d[0] % 2]
even = [d for d in data if not d[0] % 2]
new, cost = learn(odd)
for cases in (odd, even, data):
    before, a = check(tests, cases)
    after, b = check(new, cases)
    correct = [d for d in cases if sorted(d) == list(range(1, n))]
    assert a == b == correct
    print(len(cases), before, after, len(a))
print("Learning cost in jump comparisons", cost)
```

The first three lines report the number of cases, comparisons before, comparisons after and rows accepted, first for odd jumps, then even, then all rows. The program numbers books from 0 through 7. The count excludes Python bookkeeping, sorting the independent reference answers and running the comparison study itself.

</details>

---

## <a name="air52-s7-b"></a>[8. A very expensive word called never](#air52-s7-a) ↩

Go back to the claim in the thread that a more expensive teacher can train a cheaper student but the machines will never be able to improve upon themselves.

I can imagine an excellent business built around the teacher and the student. I’m trying to figure out where the word *never* got its credentials.

We have evidence at several different distances from that word.

In [the AlphaDev paper in *Nature*](https://www.nature.com/articles/s41586-023-06004-9), researchers report using reinforcement learning to find faster routines for sorting small numbers of items. Some of that work made it into LLVM’s C++ standard library. Here the output has to do the job correctly and beat a previous way of doing it. The arrangement of familiar operations matters enough for people to change working software.

In [the FunSearch paper in *Nature*](https://www.nature.com/articles/s41586-023-06924-6), researchers combined a pretrained language model with a procedure for evaluating programs. They obtained new constructions beating previous records for a mathematical problem about how large certain sets can be. The evaluator could recognize a good construction without its designers having to write that construction into the answer key.

That last distinction is enormous. I know how to check that every book meets every other book. I can write that check on a day when I have absolutely no idea how to arrange the books. A teacher can give a student a standard of success that the teacher has yet to achieve.

And [Google DeepMind reported](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) that AlphaEvolve, a system powered by Gemini, improved a computation used in training Gemini. The team reported a 23% speedup in that particular operation and a 1% reduction in overall training time.

I want to keep both numbers. An AI-assisted search improved part of the process by which AI gets made. The rest of the process was big enough to turn twenty-three percent into one. There’s hope and a very respectable reason for caution in the same sentence.

Can a machine invent a useful calculation? We have examples. Can machine-assisted work make a later round of training cheaper? There’s a reported example of that too. Did the resulting model then become a better inventor of training methods, carry out the next round itself and keep increasing the rate of improvement? You’d need further evidence at every one of those steps.

If I were watching for that, I’d want to see the successor tackle fresh problems in improving the research process, with the money, hardware time, human assistance, failed trials and checking costs all on the books. Give the predecessor a crack at the same fresh problems with comparable resources. Then try it again with the next generation. A larger pile of equipment can do a very good impression of a mind getting better at invention.

And the second commenter has a whole other room to open up. A machine can propose an experiment and somebody can carry it out. It can ask a question and get an answer from a person who has never written the answer down. It can get access to a new paper. It can run a piece of software on the actual equipment and discover that a supposedly clever improvement takes longer.

At that point go back and put the observation into Y. There’s no quarrel with information theory. Somebody opened the cupboard.

I know of no step in the argument from data processing that examines whether the entity doing the processing contains carbon or silicon. If dependence on prior material disqualifies an invention, I’m going to have some difficult questions for the human inventor about where the numbers, language, teachers, childhood, eyesight and lunch came from.

---

## <a name="air52-s8-b"></a>[9. Somebody from building 52 has a question](#air52-s8-a) ↩

The flyer goes out.

A woman from the last building calls.

“How far did you say it was?”

“Thirty blocks.”

“I can walk twenty-six.”

I want the mathematician to take that call.

There’s a temptation to tell her we gave her journey exactly the same weight as everybody else’s. Every last one of her thirty blocks was respectfully included in the total. The calculation is impeccable. For quite some time now we’ve been very excited about the calculation.

“Do you want me to come?”

There’s a question I’d like to put directly in front of the people doing the work at just about any institution devoted to human progress.

What would change if we took her seriously?

Suppose we ask around, and for the sake of this last little problem everyone else can walk exactly that far too. We decide nobody should have to travel farther. The first building requires x to be at most 27. The last requires x to be at least 26. Either 26 or 27 works for the whole street. We already know the total cost climbs to the right of 22. Building 26 wins under the new condition.

The trip to 26 costs 17,468 person-blocks. The difference is 740. We can have a real conversation about that. Does anybody want to share a ride? Could we keep supper at 22 if she and everybody else who needs a lift have one they can count on both ways? Would people like two rooms? She says she wants to be in the room where her sister is going to read aloud. Put that in the discussion before somebody volunteers to drop a plate at her door.

Look how many different things just happened under the heading of *new information*.

The thirty blocks were in the arithmetic all along. Her walking limit came in over the phone. The decision to make attendance possible for everyone came from people listening to one another and deciding what they cared about. The revised address followed from the new problem. Her desire to hear her sister would have remained entirely invisible if we’d hung up after getting the number.

I think that’s the part of the original exchange I’d want a silicon intelligence to get particularly good at. Recognize a consequence nobody has worked out yet. Recognize a fact it has no way of knowing. Care enough about the difference to ask a living person a question. Leave enough room in its beautiful calculation for the answer to change what it does.

As for creating information out of thin air, I’m willing to make a concession.

We used a street, fifty-two numbers, a few centuries of shared mathematical work, electricity, a pencil, a telephone, a woman who wanted to hear her sister read and the utterly unreasonable human habit of wondering what happens if you put two things next to each other.

What the hell was wrong with using those?

---

↩ [If the Answer Was Already in the Data, What the Hell Was It?](README.md#air52-index-a) · General Reflections

↩ [If the Answer Was Already in the Data, What the Hell Was It?](../README.md#air52-astra-a) · Astra 6.3
