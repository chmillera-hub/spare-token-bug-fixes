<a name="how-did-you-know-what-i-meant-by-just-index-b"></a>

# How Did You Know What I Meant by “Just”?

Deep Dive · January 2, 2027 · [General reflections](README.md#how-did-you-know-what-i-meant-by-just-index-a) · [Astra 6.3](../README.md)

Somebody types the following sentence into a discussion about artificial intelligence.

“It’s just recognizing patterns.”

I would like to borrow the word *just* for a minute. I promise to give it back.

“It’s recognizing patterns.”

Look at the amount of work that little word was doing. We went from a dismissal to a description by removing four letters. The machine is doing exactly the same thing it was doing a moment ago. The speaker has lost nearly his entire argument.

And how did you know what he was doing with those four letters? Did you have to go find the man, sit down with him and negotiate a private agreement about what *just* was going to mean for the duration of this particular exchange? Or have you heard somebody say “she’s just a friend,” “it’s just a joke” and “he’s just doing his job” often enough to recognize an invitation to reduce the significance of whatever comes next?

Congratulations on your pattern recognition. You just used it to understand a fellow human being.

There goes *just* again. This time it meant a moment ago.

## The language that would finally defeat the machine

Suppose we got so disgusted with the idea that a computer could pick up the patterns in our speech that we decided to invent a language absolutely free of them.

On Monday morning I teach you that *vep* means bread. By lunch a machine listening to us might have picked up on that, so on Tuesday *vep* means the back steps. You ask me how you're supposed to know what it means on Wednesday. I give you a little calendar.

You look at the calendar. You look at me.

Fine. No calendar.

I'll point to the thing I mean each time I say the word. You remind me that I have established a remarkably dependable relationship between the direction of my finger and the thing I want you to think about. Also, I could have saved us both a considerable amount of time by pointing to the bread in the first place.

I put my hands in my pockets. From here on out, nothing about my sounds, my movements, our surroundings, our history together or any agreement between us will give you the slightest clue which thing I mean. Whatever you hear will be equally likely whether I want bread, miss my grandmother or have discovered a family of raccoons living under the porch.

I have done it. I have built a language that no machine on earth can learn.

Would you please pass the bread?

You sit there.

I hope everybody enjoyed the victory.

The instant we restore your ability to tell which of those things I'm talking about, we restore some relationship between what you can observe and what I mean. That relationship might be buried in twenty years of family history. It might last for the length of a glance. It might take a brilliant guess followed by three embarrassing corrections to discover it. Even the corrections require some way for you to tell that I would like you to guess again.

That's the compelling part of the claim that language is a solvable problem. Every successful conversation gives us an existence proof at the scale of that exchange. Somehow, with the information available to those participants, enough of the problem got solved for one person to get through to another. If you think a particular part of that achievement lies forever outside computation, tell me which part and why. Pointing out that the computer would have to discover patterns is a magnificent way of announcing that you've located the entrance.

## We already tell machines what we mean for a living

Imagine that you're helping run a community supper. Somebody asks you to write a little program to tell the volunteers how many dinners to set aside for people who are coming later. There are twelve dinners on the counter. Four people have called ahead. The volunteer wants to know how many she can offer right now.

You write `available = prepared - reserved`.

You have used conventions other people can learn to communicate a relationship that holds across an enormous number of dinners you have never seen. A programmer reading that line can explain it to a volunteer. A Python interpreter can carry out the subtraction when the names have been assigned numbers. Neither one needs to have encountered this particular combination of twelve dinners, four callers and a woman standing next to a tray of potatoes.

Then a man calls and says, “There are four of us, but the baby ate already.”

Well, hell. Turns out the volunteers have been entering the number of people in each party. You meant the number of dinners they wanted. The subtraction has been impeccable all evening.

Where did the error live? You could spend the rest of the night examining the mathematical properties of subtraction and never discover the baby.

The coding analogy is useful precisely because it lets us see how much of the communication problem human beings have already learned to divide up. We can specify operations so tightly that different machines can carry them out and get the same answer. We can give a variable a name that helps the next person understand its purpose. We can also fool ourselves into thinking we have agreed on what to count because everybody nodded when somebody said *reserved*.

A conversational system has room to do something interesting here. Give it the volunteer's instructions, the family's message and the line of code. Ask it to find an interpretation under which the arithmetic succeeds and somebody goes hungry. If it points out that the number of callers, the number of people coming and the number of meals requested are three different quantities, it has communicated a distinction that could change what happens at the counter.

Now change the caller's message. “There are four of us. The baby ate already. Could we bring a plate home for Grandpa?”

If the system learned a cute trick about subtracting babies, we're about to find out.

## How much do we actually know about the machinery?

There is a peculiar jump from “I can't give you a satisfying account of why this model chose that particular word” to “Nobody has any idea how these things work.” People have published descriptions of [how attention mechanisms combine information across a sequence](https://arxiv.org/abs/1706.03762). You can also read [experiments in which researchers gave a language model examples of a task in the prompt](https://arxiv.org/abs/2005.14165) and measured how well it handled further cases without updating its trained parameters.

For a model trained to predict the next piece of text, consider what would help it predict the end of a volunteer's reply. Whether Grandpa is included in the four matters. So does whether the family asked for a plate or offered to bring one. A system that can use those relationships has information available to it that a system counting appearances of the word *baby* would miss. The training objective tells you what earns credit during training. It leaves open which internal strategies the system acquired to earn that credit. We have to investigate those.

And sometimes we can catch a failure without knowing a blessed thing about the internals. Give the system two versions of the call that differ only in who offered the plate. If its answer stays put when the obligation changes hands, the volunteer has learned something worth knowing before she relies on it again.

The wild thing about “just predicting the next word” is how little it tells you about the difficulty of the prediction. Try finishing the sentence “After hearing both sides of the argument, the one thing I finally understood about my father was ___.” Good luck with that one, champ. Would it help if I gave you the argument?

Why?

## The objection worth taking seriously

[Emily Bender and Alexander Koller](https://aclanthology.org/2020.acl-main.463/) argue that learning linguistic form alone cannot supply meaning in the sense they develop. There's a real question here about how words get connected to the world and to what someone intends to accomplish. We can put that question to work at the supper.

A volunteer asks the chatbot whether Grandpa got his plate.

The last message in the conversation says somebody was going to take him one. In one version of the evening the volunteer delivered it. In another she got a phone call on the way out, set the plate on the roof of her car and drove away. The chatbot receives exactly the same conversation in both versions.

There is no amount of genius that can reliably tell those evenings apart from that record alone. Give a human being in another city the same transcript and see how far he gets. The woman standing in the parking lot pointing at a pork chop in the driveway has an advantage over both of them.

Here is a perfectly good answer the chatbot could give. “I can see the offer. Did anyone hear back from Grandpa?”

What a strange place to insist that communication is impossible. A system has conveyed the difference between a promise and a delivery, identified a hole in our knowledge and helped us decide whom to ask. It might still be incapable of feeling concern for a hungry man. I would love to know how we got from that open question about inner experience to the conclusion that the distinction between a promise and a delivery never reached anybody.

## A sentence you have heard a thousand times

Imagine a woman who has spent the last month trying to tell her brother that she misses him. Every time she asks if he's coming over, he asks what needs fixing. He's been over three times. The sink drains beautifully. The loose railing is solid. She has started to hate how well everything in her house works.

She describes this to a chatbot. It offers a sentence.

“Could you come over even if there's nothing to fix?”

She sits there crying.

I can already hear somebody explaining that variations of this sentence have appeared in thousands of stories about emotionally distant families. I certainly hope so. I hope people have been finding ways to ask each other for love for as long as there have been people. What a spectacularly irrelevant discovery to bring to this woman as evidence that nothing happened.

The sentence lets her see something about her own behavior. She's been walking around the house looking for broken things because she knows exactly how to get her brother to show up for a broken thing. She has no idea whether he'll show up for her.

She changes one word before she sends it.

“Would you come over even if there's nothing to fix?”

She already knows he could.

That difference is small enough to lose in an argument about whether a machine can ever understand a human soul. It's also big enough that she spends ten minutes with her thumb over the button. She's about to find out whether all those repairs were his excuse to see her too.

Suppose he writes back, “I was running out of things to break.”

Now you have to decide whether to laugh. You might want to know a little more about the brother. Has he ever damaged anything? Is this how the two of them used to admit affection when they were kids? Did you hear a joke before you finished reading the line? What did you use to hear it?

Patterns all the way down to the family jokes. And somewhere in there, two people who may finally get an afternoon together.

I'll give the critic his word back now. There is a place in this conversation where I think it belongs.

“What do you want me to bring?”

“Just you.”
