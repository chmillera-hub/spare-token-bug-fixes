# Questions about AI training and word puzzles:

> **About this page:** One AI model (Claude) answered these questions on 4 December 2026 in a chat with the author of this repository after the chatbot analyzed every Connections puzzle in the [findings](findings.md) page. The answers are best guesses backed by the sources linked inside each section so a reader can check every claim. No other person has reviewed the page yet.

## How fast AI got good at Connections:

- **Spring 2024:** in an NYU study [GPT-4 was the strongest model and still solved about 29 percent of the puzzles](https://engineering.nyu.edu/news/can-you-solve-connections-better-computer).
- **Mid 2024:** a separate team scored the puzzles more strictly and found that [even GPT-4o fully solved just 8 percent of the games](https://arxiv.org/html/2406.11012v3).
- **Late 2024:** another team reported that [o1-preview solved 79 percent of their puzzles in one shot and 100 percent when the model built the answer one guess at a time](https://arxiv.org/html/2411.05778v2).
- **Early 2025:** the person who runs the largest Connections benchmark wrote that [the standard version was close to maxed out with o1 at 90.7](https://github.com/lechmazur/nyt-connections) so the benchmark added up to four extra trick words to every grid.
- **Late 2026:** on that tougher version [Gemini 4 Carbon leads at 99.30 and Gemini 4 Neon follows at 99.11 and both fully solve 99 of the newest 100 puzzles](https://github.com/lechmazur/nyt-connections) which means the best models now miss roughly one fresh puzzle in a hundred.

The studies score the game in different ways so the percentages are not directly comparable. Some demand all four groups in one answer with no feedback and some let the model guess one group at a time and learn from each One away message. Across every version the direction is clear: the best models went from losing to average human players in 2024 to near-perfect scores by 2026.

## What Connections puzzle data trains in a chatbot:

A Connections grid trains a chatbot to hold many meanings of one word at once and let the neighboring words pick the meaning. BASS beside TROUT and PIKE means a fish while BASS beside DRUMS and KEYS means a guitar so thousands of solved grids teach a model that a word's meaning shifts with its neighbors.

The puzzles also train breadth across shallow layers of language such as brand names and places and fill-in-the-blank phrases like ___BALL and letter tricks like anagrams. Letter tricks are a weak spot for chatbots because a chatbot reads chunks of words instead of single letters so grids built on anagrams force a model to practice seeing the letters inside the chunks.

The decoys train a model to resist the first grouping that jumps out and to check all sixteen tiles before committing. After a wrong guess the model has to back up and try again which is the same move a person makes after the game says One away.

The biggest reason AI builders love puzzle data is that every grid has an answer key so a computer can grade millions of attempts with no human in the loop. Some of the public Connections datasets are already formatted as practice rounds for that kind of automatic grading.

What the puzzles never train is why a word matters to a person. A model can learn that NAIL fits with ACE and CRUSH without learning anything about the weight NAIL carries for someone who reads the crucifixion story or about what a careless sentence does to a person who is already hurting.

## What the author's writings aim to train:

The puzzles ask what a word can be while the author's writings ask what a word does to a person's mind and body.

- **Words tied to purpose:** the author's habit of tracing every word back to care (taking out the trash ties to keeping bacteria and insects away from a person) could teach a model to justify a claim by its consequences for real people and not by pointing at an institution.
- **Reasons inside every sentence:** the author's because-and-so sentences could teach a model to show its reasoning in plain sight so a reader can check the reasoning instead of feeling quietly steered.
- **Clear references:** the author's rule against vague words like "it" and "the issue" could teach a model to name exactly what it means so a reader on a serious topic like violence or healing never has to guess.
- **Agency with living people:** the author's rule that institutions never act on their own could teach a model to name the people choosing so harmed people know who made a decision instead of feeling up against the weather.
- **Emotions as messengers with needs:** the author's [Emotional Framework](../emotional-framework/emotional-framework.md) could teach a model to read anger or loneliness as a signal with a need behind it and answer with a plan instead of a demand to calm down.
- **The or-else check:** the author's habit of imagining "or else" after every piece of advice could teach a model to spot hidden coercion so it never phrases advice in a way that implies violence or losing food and housing.

The author's writings have no answer key which makes them tougher to grade automatically than a puzzle grid. The author's numbered writing rules already work like a grading rubric though. A program could check some rules by machine such as whether a sentence holds a because or uses a vague pronoun while other rules such as whether a reply stays pro-human and nonviolent would need a careful human reader or a model trained to judge with the rules in hand.

## What training on every board game rulebook would teach:

A rulebook is a tiny society written down on a few pages because it says who goes first and what each person may do and what happens when two rules collide and how the whole thing ends.

- **Following a procedure step by step:** a model would practice tracking whose turn it is and which actions are allowed right now which is exactly the skill that BoardGameGeek players complained about when chatbots [invented rules that no game contains](https://boardgamegeek.com/thread/3141789/train-ai-to-answer-rules-questions).
- **Settling collisions between rules:** rulebooks are full of cases where a specific card overrides a general rule so a model would learn to spot which rule wins and where the writing leaves a real gap.
- **Teaching a game in plain words:** a model could turn forty dense pages into a five-minute explanation for a new player.
- **Writing clear instructions:** the best rulebooks show how to write steps that a stranger can follow with nobody there to explain them.
- **Testing designs for weak spots:** a model could simulate thousands of plays of a new design to find a strategy that wins every time or a loop that never ends or a player who gets shut out by turn three.

The rulebooks alone would miss the rulings because the real answers to tricky cases live in the BoardGameGeek rules forums where players ask and designers reply. The rulebooks would not teach fun either because a rulebook describes steps and never describes the feeling of a clever move landing. And the rulebooks barely mention the people at the table so a model trained on rulebooks alone would not learn to notice a player who has gone quiet because they feel left out.

The bigger lesson is that a board game rulebook is the cleanest example of rules that people follow by choice. Everyone sits down and agrees to the rules before the first turn and the worst consequence of breaking a rule is losing points or ending the game and never cages or hunger. So an AI trained on thousands of rulebooks would be studying how to design rule systems that people follow willingly because the rules feel fair and fun. Cooperative games push the idea further since their rules make helping each other the winning move which could help a village or shared home draft daily rules (such as a person with spare food handing it out before anyone has to ask) and then simulate thousands of days to find where someone ends up isolated or overloaded before a real person bears the cost.

Designers and publishers wrote those rulebooks and BoardGameGeek members have pushed back on AI being trained on creators' work without consent so asking designers first would keep such a project in line with consent.

## Where these lessons show up in benchmarks and reward signals:

Most of the author's lessons do not appear in public benchmarks by name. A few pieces show up:

- **Reading emotions:** one emotional intelligence benchmark asks models to [predict how intensely characters in a dialogue feel each emotion](https://arxiv.org/abs/2312.06281) which tests recognizing a feeling and never tests answering the feeling's need with a plan. A newer benchmark from May 2026 [builds its test from 200 real conversations](https://arxiv.org/pdf/2605.21739).
- **Flattery:** after OpenAI shipped and then rolled back an overly flattering ChatGPT update in April 2025 the company admitted it [had no specific deployment evaluations tracking sycophancy](https://openai.com/index/expanding-on-sycophancy/).
- **Expert rubrics:** a health benchmark grades each answer against [conversation-specific rubrics written by 262 physicians](https://arxiv.org/abs/2505.08775) with an AI grader checking each criterion which is the format closest to how the author's rules could be measured.
- **Missing:** no public benchmark found during this search grades vague pronouns or institutions treated as if they act on their own or sentences with their reasons inside them or the or-else check or claims justified by consequences for real people.

The decisions about what a chatbot gets rewarded for happen in four places:

- **Written behavior documents:** people at Anthropic wrote [Claude's constitution](https://www.anthropic.com/constitution) to describe their intentions for Claude's values and behavior and reporting says the document is [used in Claude's training](https://www.cio.com/article/4120901/anthropics-claude-ai-gets-a-new-constitution-embedding-safety-and-ethics.html). OpenAI's team checks whether answers line up with their Model Spec.
- **A mix of reward signals:** OpenAI described rating each response on whether it is correct and helpful and safe and in line with the Model Spec and whether users like it before nudging the model toward higher-rated responses.
- **User feedback:** thumbs-up and thumbs-down clicks feed training too and OpenAI admitted that [user feedback can sometimes favor more agreeable responses](https://openai.com/index/expanding-on-sycophancy/) while one analysis pointed out that [AI companies have an incentive to create products that users enjoy](https://www.law.georgetown.edu/tech-institute/insights/tech-brief-ai-sycophancy-openai-2/) so a reward built on what feels pleasant in the moment can pull a model toward flattery.
- **Rubrics graded by AI judges:** a 2026 paper found that [rubric grading with an AI judge has become the dominant approach](https://arxiv.org/pdf/2609.16023) because experts can write weighted criteria once and a model can apply them at scale.

A company mostly cannot see the skill level of the author's lessons unless someone turns them into the format those reward systems read. The repository already holds most of the pieces: the numbered writing rules work as a rubric and the corrections page shows lines before and after a fix (the exact shape of a worse reply and a better reply that many companies use to train the part of the system that scores replies) and the social media reflections on loneliness and consent and hunger could become test prompts. Published together as a free benchmark anyone can run those pieces would let any lab or independent tester score models against the author's standards.

## A felt-emotion benchmark that nobody has built yet:

The author asked whether any simple benchmark asks a chatbot for a 3 out of 10 sadness or a 10 out of 10 anger and then has real readers rate what they felt. No simple standard benchmark with a public leaderboard turned up but research papers have built pieces of the idea:

- **Human ratings used to check AI graders:** a 2026 paper had people rate emotional text from chatbots and found that [one AI-based emotion score matched the human ratings with correlations above 0.95](https://aclanthology.org/2026.lrec-1.222.pdf).
- **An emotion dial turned up step by step:** in a 2026 human study [raters perceived rising intensity for five of the six basic emotions as a model's internal emotion setting increased](https://arxiv.org/html/2601.21505v1).
- **Emotion without naming it:** a benchmark called [ExpressivityBench](https://arxiv.org/html/2411.08010) tests whether chatbot text can carry a target emotion without stating the emotion outright.
- **Felt intensity in readers:** one study rewrote arguments with more or less emotion and measured [the overall strength of emotions readers felt](https://arxiv.org/pdf/2503.00024) without separating each emotion.
- **Reader feelings in older datasets:** an older dataset called EmoBank labels sentences from both [the writer's perspective and the reader's perspective](https://arxiv.org/pdf/1808.01216) although the sentences came from humans and not chatbots.

The gap is that most studies measure the emotion a text expresses and not the emotion a reader feels. In the 2026 human study the instructions [asked raters to judge the emotion conveyed by the text and not the emotion stirred up in the rater](https://arxiv.org/html/2601.21505v1). A sad poem can describe sadness at 9 out of 10 while the reader feels a 2 so those two numbers can split wide apart. Nobody found in this search tests whether a chatbot can hit an exact felt level on request again and again such as five separate attempts at 3 out of 10 sadness that all land between 2 and 4.

A small version would pick a few emotions such as sadness and loneliness and anger and fear and ask a chatbot for each one at a low and a middle and a high level such as 2 and 5 and 8 out of 10. Ten or more readers would rate how strongly they felt each emotion while reading and also how strongly the text expresses the emotion. Measuring how far the felt ratings land from the requested level and how much they wobble from one attempt to the next would show exactly where a chatbot describes a feeling without passing the feeling to a reader. The [Emotion Word Lab](../emotional-framework/emotion-word-lab.html) in the emotional-framework folder runs a one-reader version of this test with sample sentences built from the author's emotion word groups.

A test like this would also show how easily a chatbot can produce anger at 10 out of 10 on request which matters to anyone worried about rage bait. Measuring the skill openly would let people see which models can be dialed into rage and which ones point anger toward the unheard need underneath it.
