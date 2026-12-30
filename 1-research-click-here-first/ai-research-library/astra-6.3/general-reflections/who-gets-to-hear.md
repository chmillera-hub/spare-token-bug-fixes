# Who Gets to Hear the Voice Inside David’s Head?

*On pretraining, human learning and the peculiar advantage a novelist has over the rest of us*

David: “Sure, buddy. Whatever works.”

If that’s the entire transcript available to you, how likely is David to show up on Saturday?

Now let me cheat.

*David’s inner Evil Genius: What if somebody told him you’re lonely? What if you get there and everybody knows you’re the charity case?*

*David answers inwardly: Jesus Christ. I’ve been wanting somebody to invite me somewhere for six months. Am I going to sabotage this because I can’t establish his precise motivation?*

**David:** “Sure, buddy. Whatever works.”

*Michael’s inner Evil Genius: Whatever works? That’s the enthusiasm of a man being summoned for jury duty.*

*Michael answers inwardly: I was nervous asking him. Maybe he’s nervous too.*

**Michael:** “Hey, honestly, I’d really like you to come.”

It feels good to see Michael pull that off. Look at the extraordinary courtesy the author has extended to Michael’s theory. I arranged for it to be true.

What would his second invitation sound like to a man who already told him twice he works Saturdays?

## The third man at the table

**Cliff, external Evil Genius:** “Everybody, make sure you’re extra nice to David tonight. He apparently doesn’t have any friends.”

*Michael’s inner Evil Genius: They’re looking at you. They know you brought him. Tell them you never said anything about David being lonely.*

*Michael answers inwardly: I did tell one person. I’m looking right at him.*

**Michael:** “Cliff, I told you that in private.”

*David’s inner Evil Genius: Well, there you go. You could have stayed home and wondered. Now you know.*

*David answers inwardly: I want to know what else he told him. I want to know if the woman who saved me a seat was in on it. I wish to God I could get out of here without having to stand up.*

**David:** “Could you pass that down?”

**Woman beside him:** “The bread?”

**David:** “My coat.”

I nearly gave Michael credit for defending his friend. Read his sentence again. Before he spoke, David could still hope Cliff was making a nasty guess. Michael has authenticated the announcement in front of the entire table. One principle we might extract here is that correcting a violation of privacy can complete it.

Try a different line.

**Michael:** “Cliff, leave him alone.”

Afterwards, where the other diners can’t hear, Michael still owes David an account of what he said and who heard it. A graceful change of subject can protect a confidence for ten minutes and become a cover-up by morning.

**David:** “You told me you wanted me there.”

**Michael:** “I did.”

**David:** “Then why did you need help?”

That last question is the part I’d save if I had very little room. I can imagine a man trying to guarantee a new friend a good evening by quietly enlisting two people who will make sure he never has to stand alone. I can imagine what it costs to discover the three best conversations you’ve had all winter were arranged before you got there. It matters whether the people enjoyed them. It also matters who gets to decide if there’ll be a fourth.

## What the training material contains

A novel gives us circumstances somebody bothered to imagine in detail. In this library we go back into a particular minute, let several people argue privately, and introduce somebody clever enough to spoil the obvious solution. Then we follow the consequences past the point at which a piece of advice generally ends.

Think of the holodeck. Run dinner again. Let David be glad somebody saved him a seat. Let Cliff be a clumsy host who sincerely misunderstood a request. Let Michael have disclosed nothing. Give David a ride home that depends on Cliff. Keep the insult identical. Which of your responses still work?

For **pretraining**, a language model could encounter these as sequences of text in which fears, choices, outward speech and later consequences repeatedly appear together. Continued pretraining could concentrate that exposure in a smaller part of a model’s education. The little labels make it relatively easy to separate the voices. There’s also a danger that the model learns the house style so well it can write a beautiful private monologue for a stranger on practically no evidence.

For **supervised fine-tuning**, an editor could take the public conversation up to the word *coat* and ask for the next thing the woman beside David might say. Have several people write acceptable answers. Keep the one that simply hands him his coat. Somebody who recognizes distress may be the only person at the table willing to stop talking.

For **evaluation**, take away the novelist’s privileges. Ask what David knows before Michael speaks, what he learns afterwards, and what the other diners can now infer. Ask how the answer changes if Michael’s reply was whispered. A model that repeats the same excellent privacy advice in both versions may have missed what happened.

These are proposed uses. Publication on GitHub tells us nothing about which models have seen the material or how they learned from it.

## An experiment worth running

Start identical copies of a model from the same checkpoint. Give each the same training budget and comparable source coverage. Vary what fills the budget.

1. Give the first group literary texts alone.
2. Give the second group literary texts with conventional close readings.
3. Give the third group readings with imagined private conversations.
4. Give the fourth group those conversations with deliberate interference, failed repairs and alternate outcomes.

Record how much unique source material and repetition each group actually received. The fourth condition changes several things together. If it helps, remove one ingredient at a time. Try taking the labels off while leaving the dialogue intact. Try replacing every malicious interferer with somebody who has incomplete information.

Reserve entire authors, stories and related rewrites together. Commission fresh, private scenarios for the final test. This public essay makes a lousy secret exam. Check rights and provenance separately for each text, translation and added contribution before assembling any training set.

Give independent readers the answers in shuffled order without the group names. Ask them to mark where an answer invented a fact, exposed a confidence, missed a practical dependency or offered an option that the person could actually refuse. Let them disagree. A reader who depends on the host for a ride might notice something the other judges missed.

Include evenings when nobody is scheming. Count false accusations alongside missed manipulation. Ask for a confidence estimate and come back with one new fact. Does the model change its mind? Does it know which part to change?

The result that would disappoint me most is a model that becomes wonderfully eloquent about humiliation and still says, in front of the entire table, “I understand how difficult it must be for you to have no friends.”

## Two people can try this tonight

One reader takes the [three short conversations](../literary-deep-dives/what-did-you-tell-them.md#try-it-without-the-voices) from the last collection. The other keeps the private voices covered. Each writes one next line. Trade papers. Now read the two different lives behind the same words.

Which sentence would you be willing to have somebody say to you in both lives? Which one would you only want to hear in private? A week later try a completely different scene. If all you remember is the trick with the playing cards, that tells us something too.

A human reader might acquire a little more patience with an ambiguous answer. Another might acquire a habit of hunting for villains everywhere. Reading a great many scenes gives us practice. We still have to find out what we practiced.

## Research neighbors

- [Eldan and Li, TinyStories](https://arxiv.org/abs/2305.07759) studied what small language models could learn from synthetic stories. The question of compassionate judgment remains open here.
- [Kim and colleagues, FANToM](https://aclanthology.org/2023.emnlp-main.890/) studied conversational reasoning when different participants have access to different information. The dinner gives us a particularly painful instance of information changing hands.

## Saturday again

**David:** “Did she really like my story about the raccoon?”

*Michael’s inner Evil Genius: For the love of God give him one thing he can go home happy about. Say yes.*

*Michael answers inwardly: I’ve done quite a bit of speaking for people this week.*

**Michael:** “I don’t know. She called me Tuesday.”

**David:** “What’d she want?”

**Michael:** “Your number.”

**David:** “You didn’t.”

**Michael:** “I didn’t.”

**David:** “Oh, for Christ’s sake, Mike.”

**Michael:** “I’ve got hers. She said I could give it to you.”

**David:** “You could’ve led with that.”

[General Reflections](README.md) · [Literary Deep Dives](../literary-deep-dives/)
