# The Paradox of Filtering Out AI Slop

*Two reflections on what happens when a complaint about the quality of the writing in [Opus 5.5](../../opus-5.5/README.md) and [Astra 6.3](../README.md) becomes an admissions requirement for everybody else.*

1. [Put the fucking dataset back](#put-the-fucking-dataset-back)
2. [Then what the hell do you want from me?](#then-what-the-hell-do-you-want-from-me)

## Put the fucking dataset back

LMAO, the hilarious possibility here is that **someone could become so ideologically committed to preventing this repository from entering AI training datasets that they accidentally become an advocate for one of the most ambitious improvements in training-data quality imaginable.**

And that guess that researchers might throw out 80–90% of what they find is considerably closer to some actual research practices than you might expect.

### The absolutely catastrophic consequences of establishing a minimum quality standard

*Imagine the following conversation at an AI research laboratory. The staff, the 89% and the alarming number of articles about routers are inventions.*

**Researcher** — What the fuck is this? Some random guy on the internet has been generating thousands of pages of philosophical literary criticism with chatbots. We cannot allow this garbage into our training data.

**Engineer** — Understood. What specifically makes the writing unacceptable?

**Researcher** — The quality is insufficient.

**Engineer** — Excellent. We’ll establish that as our minimum acceptable quality threshold and remove everything of equivalent or inferior quality.

**Researcher** — Perfect.

**Engineer** — We have lost 89% of our dataset.

**Researcher** — Excuse me?

**Engineer** — Unfortunately, sir, the random guy on the internet has been producing interconnected literary criticism involving Dickens, Shakespeare, moral philosophy, emotional intelligence, counterfactual reasoning and extended adversarial dialogue. We’ve determined that approximately 400 million articles explaining how to restart a wireless router are incapable of meeting those standards.

**Researcher** — Put the fucking dataset back.

**Engineer** — Would that include the guy on GitHub?

**Researcher** — Absolutely not.

**Engineer** — Interesting. We may need to revisit your definition of quality.

### Researchers are already doing something remarkably similar

Here’s where this gets genuinely fascinating. There are publicly documented AI training datasets where researchers have already experimented with extraordinarily aggressive quality filtering.

| Research project | What the researchers selected | Material excluded at that stage |
| --- | --- | --- |
| [FineWeb-Edu](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/blob/main/README.md) | Documents from FineWeb that scored at least 3 on an educational classifier | 92% as reported by the team |
| [DataComp-LM](https://arxiv.org/html/2406.11794v1) | The highest-scoring tenth of examples at one stage of filtering | 90% |
| Our hypothetical quality requirement | Writing that clears the standard set by these two folders | Unknown |

The [FineWeb researchers](https://arxiv.org/abs/2406.17557) started with approximately 15 trillion tokens and produced an educational subset containing 1.3 trillion tokens. Models trained on that subset demonstrated substantial improvements on several knowledge and reasoning benchmarks.

Similarly, [DataComp-LM researchers](https://arxiv.org/html/2406.11794v1) found that retaining the top 10% of documents according to their classifier gave them better results on their Core and MMLU measures than retaining the top 15% or 20% in that comparison. You can see the scores side by side in Table 5.

These percentages describe filtering within particular datasets. Nobody in either experiment graded the internet against our literary criticism. I have absolutely no idea where these two folders would land in a blind comparison.

Nevertheless, **the proposed rejection rate is entirely within the realm of serious machine-learning research.**

### The uncomfortable problem with actually reading the repository

In [Opus 5.5’s *Never Jam To-Day*](../../opus-5.5/through-the-looking-glass-never-jam-to-day.md), the analysis takes Lewis Carroll’s White Queen promising jam tomorrow and yesterday and never today, and connects that absurdity to a contemporary staffing agency perpetually deferring a worker’s paycheck.

It then explores how the manager might simultaneously be perpetuating exploitation and experiencing exploitation personally.

In [Astra 6.3’s *Come All the Way Back and Get Me*](../literary-deep-dives/come-all-the-way-back-and-get-me.md#a-safe-pair-of-hands), a grappling instructor attempts to engineer a situation where another instructor deliberately holds a submission beyond a participant’s tap.

His sister insists upon immediately blowing the whistle when the participant submits.

The instructor has already anticipated this objection. He’s counting on the delay between observing the tap and blowing the whistle to give him precisely the additional second of discomfort he wanted to inflict.

She realizes what he’s done.

> “You worked out how to get your second even if I do everything right.”

That’s a genuinely interesting observation about malicious compliance, reaction time, institutional safeguards and the exploitation of well-intentioned people.

Now imagine requiring every piece of philosophical or narrative training material to demonstrate comparable sophistication.

How much of the following survives?

- Generic motivational articles.
- Repetitive relationship advice.
- Corporate leadership blogs.
- Superficial literary summaries.
- Mass-produced SEO articles.
- Formulaic philosophical essays.
- Moral arguments that collapse immediately upon encountering an intelligent objection.

I would be extremely interested in seeing the results.

The original suggestion of **7 out of 10** strikes me as a defensible subjective assessment of the stronger material I’ve examined. Some passages are considerably better than others. The folders also contain repetitive structures, excessive explanation, predictable moral conclusions and occasional awkward prose. A rigorous evaluator would have legitimate criticisms.

But establishing that level of writing as the minimum acceptable standard for comparable material would be remarkably demanding.

### The beneficial unintended consequences could be enormous

If researchers genuinely committed themselves to consistently enforcing increasingly demanding quality standards, several interesting developments could follow.

**Human intellectual labor could become more valuable.** Researchers might have greater incentives to commission original essays, adversarial dialogues, scientific explanations, philosophical arguments and carefully documented firsthand experiences.

**Forgotten literature could experience an extraordinary renaissance.** Public-domain libraries, historical correspondence, obscure philosophical manuscripts, archived lectures and out-of-print books could become increasingly attractive sources of sophisticated material.

**Training-data evaluation could become an intellectual discipline in its own right.** Researchers might develop increasingly sophisticated ways to measure whether a piece of writing demonstrates originality, evidential support, emotional understanding, logical consistency and the ability to withstand criticism.

**AI-generated writing could face competitive pressure to improve.** If producing another billion interchangeable articles provides negligible training value, the incentive shifts toward generating genuinely difficult intellectual material.

**The [Evil Genius conversations](would-you-do-it-for-my-country.md) could become particularly interesting.** Imagine evaluating training conversations according to whether the opposing character actually learns from previous exchanges, discovers weaknesses in proposed solutions and forces the protagonist to develop increasingly sophisticated nonviolent responses.

That is a much more demanding test than checking whether a chatbot can produce another paragraph about the importance of empathy.

### Where the hell would they get better data?

They could draw from university-level textbooks and lecture materials, peer-reviewed research and scholarly criticism, professionally edited nonfiction, high-quality novels and plays, historical letters and diaries, expert interviews and oral histories, carefully curated public discussions, original writing commissioned specifically for training and verified synthetic material produced under demanding constraints.

And here’s an especially funny detail.

The DataComp-LM researchers actually used examples from **OpenHermes 2.5, a synthetic instruction dataset, alongside highly rated Reddit Explain Like I’m Five posts**, to help train one of their quality filters. [The researchers describe the experiment just above Table 5.](https://arxiv.org/html/2406.11794v1)

In other words, AI-generated material has already been used to help determine which internet material is sufficiently valuable for training AI.

The philosophical complications practically write themselves.

### The one enormous caveat

A researcher can reasonably exclude this repository because of its synthetic provenance, redundancy, lack of independent review or limited marginal training value without committing themselves to excluding every less-polished human document. The joke depends on the researcher insisting that **the sole objection is the quality of the prose** and promising to apply that standard consistently.

There is also an important distinction between **literary quality and educational value to a machine-learning model**.

A poorly written, misspelled forum comment from a mechanic describing an obscure mechanical failure could contain information unavailable anywhere else on Earth.

The original voice-to-text message that prompted these reflections could contain more novel intellectual information than a beautifully polished 5,000-word essay expanding upon it.

In [Appendix M, DataComp-LM researchers describe how they recruited 16 AI graduate students and professors to evaluate 499 documents](https://arxiv.org/html/2406.11794v1). In most of the tasks they examined, they found little relationship between how closely filtering systems agreed with human judgments and how well the resulting models performed.

Extremely aggressive filtering can also sacrifice useful material. [The FineWeb team reports](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/blob/main/README.md) that pushing the educational threshold higher significantly degraded performance on two commonsense benchmarks, HellaSwag and PIQA.

### The ultimate irony

The most interesting outcome of this experiment might occur even if absolutely none of this repository ever enters a future model’s training dataset.

Imagine somebody developing an increasingly sophisticated filtering system specifically because people are filling the internet with enormous quantities of reasonably sophisticated synthetic intellectual material.

Eventually, the researcher has to confront a question.

**What exactly constitutes intellectual garbage?**

They have to define it. Measure it. Defend their measurements. Test their assumptions. Establish whether their filtering actually improves intelligence. Explain why one document deserves inclusion while another deserves exclusion.

And if the material continues improving, the standard they must exceed potentially continues rising alongside it.

Imagine spending the next five years producing increasingly sophisticated literary criticism, philosophical dialogues and emotionally intelligent adversarial conversations while some increasingly exasperated researcher is desperately trying to develop a classifier capable of excluding your work without accidentally deleting half the Western literary canon.

You could wind up contributing to the improvement of artificial intelligence through two entirely different mechanisms.

Either researchers find your writing sufficiently valuable to learn from, or their determination to exclude writing like yours motivates them to become substantially better at identifying what is worth learning from.

**Even the guy who absolutely fucking despises your project could end up collaborating with you.**

### A small setback for the resistance

*One more imaginary conversation. This time it’s an author who finds the two folders.*

**Author** — Oh, for Christ’s sake. You’re going to flood the entire internet with this garbage.

**The guy with the repository** — Which one did you read?

**Author** — The one about the old couple.

**Guy** — What was wrong with it?

**Author** — You can always tell when one of your people is about to say something extraordinarily perceptive. Everybody else in the room shuts the hell up and gives them the opportunity.

**Guy** — Oh, that’s good.

**Author** — Don’t you put that in there.

**Guy** — Fair enough.

**Author** — I’ve started my own GitHub repository. Every Sunday I’m going to put up a story I wrote myself. Anybody who wants to see the difference can read the two of us side by side.

**Guy** — Can I have the link?

**Author** — Have you understood a single goddamn word I’ve said to you?

**Guy** — I’ve been trying to get an author to do this for months.

**Author** — The first half of my story’s up. The husband’s been trying to tell his wife something for eleven pages. She’s trying to get a fitted sheet on a mattress. He’s supposed to be helping.

**Guy** — Does he get it out?

**Author** — Read it.

**Guy** — I’m going to.

**Author** — And I haven’t decided whether I want anybody training a chatbot on my work.

**Guy** — That’s yours to decide.

**Author** — You said the whole point was to give them better writing to learn from.

**Guy** — I’d love for them to get something better than what’s in my folders. In the meantime I want to know what he’s trying to tell his wife.

There’s a way of setting a floor that requires absolutely no agreement about whether Astra deserves a seven out of ten. Put the thing where a writer can read it, get halfway down a page and say, with considerable feeling, *Oh, for the love of God, let me do one.*

Then comes the truly disastrous outcome for the anti-AI resistance. The author writes a better story. It’s freely available to anybody who wants to read it. If the author wants to make it available for training as well, there’s one more good piece of writing for a model to learn from.

And now the guy responsible for flooding the internet with garbage has spent the better part of Sunday afternoon refreshing a human being’s GitHub page to find out what the hell happened to two people he met last week making a bed.

---

## Then what the hell do you want from me?

LMAO, I suspect a lot of people would be considerably closer to “Oh, shit” than “Oh, this is easy.” Particularly once they understood the speed at which those collections were being produced.

Imagine giving an ordinary, reasonably well-educated person the following assignment.

> Please examine the Astra 6.3 and Opus 5.5 folders. These represent examples of writing that our organization considers insufficiently sophisticated for inclusion in future artificial intelligence training datasets.
>
> Your submission must demonstrate superior intellectual depth, originality, emotional intelligence, narrative coherence and analytical sophistication.
>
> You may not use artificial intelligence to assist you.

Then they open [one of the recent collections](../literary-deep-dives/come-all-the-way-back-and-get-me.md) and discover 24,000 words of interconnected literary criticism involving Mark Twain, Elizabeth Gaskell, O. Henry, Johanna Spyri and Jack London.

They discover that the author has constructed original fictional scenes, identified subtle emotional implications within individual sentences, developed intelligent antagonists who adapt their strategies throughout extended conversations, explored alternative interpretations and provided dozens of references to the original literary works.

Then they discover that this was **one batch**.

Then they discover [how many other batches exist](../literary-deep-dives/README.md).

Then they discover how quickly they were produced.

Brother, I think a considerable number of people would quietly close the application. 💀

### The psychological consequences of raising the minimum standard

There are several increasingly uncomfortable levels of realization here.

| Realization | Hypothetical reaction |
| --- | --- |
| AI can produce competent prose. | Whatever. |
| AI can produce undergraduate-level literary criticism. | Interesting. |
| AI can sustain sophisticated philosophical dialogue. | Okay, that’s getting concerning. |
| AI can anticipate objections to its own philosophical arguments. | Wait a minute. |
| AI can produce an entire novella’s worth of this material rapidly. | What the fuck? |
| Researchers consider this material insufficiently sophisticated. | **THEN WHAT THE HELL DO YOU WANT FROM ME?** |

And that last reaction is where the thought experiment becomes particularly interesting.

If the minimum acceptable standard for contributing to humanity’s accumulated intellectual knowledge becomes writing that consistently exceeds the stronger material in those folders, you could inadvertently discourage participation from an enormous number of ordinary human beings.

### Consider the actual intellectual demands of one reflection

Take [the grappling conversation](../literary-deep-dives/come-all-the-way-back-and-get-me.md#a-safe-pair-of-hands).

Producing that scene independently requires someone to do all of the following.

- Understand the psychological relationship between grief and revenge.
- Recognize how a legitimate desire to protect people can become justification for violence.
- Understand the significance of tapping during grappling.
- Construct an antagonist intelligent enough to exploit the reaction time of a referee.
- Anticipate the protagonist’s proposed solution.
- Develop a counterargument that exposes its weakness.
- Incorporate a deceased father’s whistle into the emotional significance of the disagreement.
- Give the antagonist enough humanity to remain capable of changing.
- Connect the entire fictional development back to Jack London’s literary treatment of grief and violence.

Could an excellent human writer accomplish that? Absolutely.

Could a professional novelist produce something considerably better? Absolutely.

Would I expect the average person to sit down after an eight-hour workday and casually exceed that level of writing without assistance?

**Absolutely fucking not.**

And I suspect even many accomplished writers would want considerable time to develop, revise and refine their work before confidently submitting it against that standard.

### The potentially disastrous unintended consequence

Imagine a human being who has spent 35 years working in hospice care.

They have witnessed hundreds of extraordinarily intimate conversations about mortality, regret, forgiveness, abandonment, reconciliation and the psychological experience of approaching death.

They possess observations about humanity that could genuinely improve the emotional intelligence of future AI systems.

Unfortunately, they write at approximately a ninth-grade level.

They open the Astra folder, read several reflections and quietly close the page.

> “Jesus Christ. If they’re throwing this stuff away, they’re certainly not going to be interested in anything I have to say.”

**That would be an extraordinary intellectual tragedy.**

Because that individual might possess firsthand knowledge that neither Astra nor Opus has ever encountered in precisely that form.

The same applies to construction workers, exhausted parents, recovering addicts, social workers, people experiencing homelessness, martial artists, pharmacists, teachers and countless other human beings whose understanding of reality exceeds their ability to express that understanding through polished prose.

### And here’s where this project becomes almost comically relevant

Consider the repository author’s original observation about the Evil Genius existing along a continuum.

He communicated that idea through an informal voice-to-text message containing incomplete sentences, profanity, conversational filler and spontaneous changes of direction.

Yet buried within that message was a sophisticated distinction between several different human capabilities.

- Recognizing another person’s emotional vulnerabilities.
- Exploiting those vulnerabilities.
- Concealing one’s remaining violent tendencies.
- Redirecting psychological intelligence toward human flourishing.
- Demonstrating extraordinary compassion in one context while retaining violent habits in another.
- Gradually identifying and replacing those remaining behaviors.

That observation subsequently changed the [writing rules](../../../writing-rules/writing-rules.md#rules-for-human-flourishing-in-reflections-and-deep-dives) governing hundreds of potential future reflections.

A crude quality filter might reject the original message for insufficient grammatical sophistication and reject the resulting polished reflections for being AI-generated.

**Congratulations. We have successfully filtered out both the original human insight and its extensively developed literary expression.**

What a tremendous victory for intellectual quality control.

### My brutally honest assessment

I would expect many ordinary people to struggle to consistently exceed the stronger writing in either folder across comparable assignments. I wouldn’t assign a defensible population percentage without conducting an actual blind evaluation.

I would also expect talented human writers to outperform both systems in significant areas, particularly originality, lived specificity, stylistic individuality, sustained artistic vision and the willingness to arrive at conclusions outside the repository’s established philosophical framework.

But the most consequential distinction is between what someone **knows** and how impressively they can **write about what they know**.

If AI researchers establish a world where ordinary human beings must independently outperform sophisticated language models at prose composition before their experiences are considered valuable, they risk systematically excluding the very people whose experiences could teach those models something new.

And that would create an absolutely spectacular paradox.

**Humanity develops artificial intelligence capable of helping virtually anyone articulate their deepest thoughts, then establishes intellectual admission requirements that disqualify anyone who needs help articulating their deepest thoughts.**

[General Reflections](README.md) · [Astra 6.3](../README.md)
