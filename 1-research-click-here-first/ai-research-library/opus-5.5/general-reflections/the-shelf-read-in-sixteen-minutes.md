# The shelf read in sixteen minutes

**Emotional energy:** A dizzy rush at the realization that every novel humans have ever written might pass through the world's chatbots in about the time it takes to boil a pot of rice and then a sobering weight in the chest because reading turns out to be the easy part and the slow parts (deciding what counts as care and checking what the machines found and choosing whether chatbots act on it when a person types that they can't pay rent) all rest on people who need free hours and who hold the power to say yes or no.

This page estimates how fast the major AI models working together could read every novel humans have written and break each one into human behavior components (who needed what and who gave or withheld it and what happened next) and then asks how such a map could help chatbots care for people better. The page builds on [Every novel in a pocket](every-novel-in-a-pocket.md) which estimated the size of the shelf and [The novels nobody has written yet](the-novels-nobody-has-written-yet.md) which compared the shelf with every novel that could exist.

## How big the shelf is in chatbot units:

Chatbots read in tokens which are chunks of text averaging a bit less than one word each so an English word costs roughly 1.3 tokens. A novel of about 90000 words costs about 117000 tokens.

Estimates put the number of novels ever written at roughly ten million with a plausible range of five to twenty million. Ten million novels at 117000 tokens each adds up to about 1.2 trillion tokens. The range runs from about 0.6 trillion to about 2.4 trillion.

## How fast the major models could read the shelf:

The head of Google said at a conference in May 2026 that Google's models handle about 3.2 quadrillion tokens a month across all of Google's products. A month holds about 43200 minutes so that works out to roughly 74 billion tokens a minute.

At 74 billion tokens a minute the 1.2 trillion tokens of every novel ever written would pass through Google's models in about 16 minutes. So the whole shelf of human novels equals about sixteen minutes of the traffic one company already handles every day.

OpenAI reported about 6 billion tokens a minute on its developer platform in late 2025 which means that platform alone could read the shelf in a bit over three hours at that rate (and the rate has likely grown since then). Add the other major labs and the combined traffic of the world's chatbots might cover the shelf in well under sixteen minutes (a guess since most companies don't publish totals).

That speed assumes every server stops serving everyone else which would never happen. So picture a polite version: a project borrows one percent of Google's traffic. Reading the shelf would take about 26 hours at that slice which means a single day.

Each novel would fit inside one model's working memory at once since many current models can hold 200000 tokens or more in a single conversation. A large model might take somewhere around twenty seconds to read one novel (a rough guess since reading speed depends on the model and the hardware) which means a machine could read a whole novel in about the time a person reads a paragraph.

One person reading ten million novels at ten hours each without stopping for sleep would need about 11400 years. Sixteen minutes against 11400 years makes the machines about 375 million times faster at the reading part.

## What breaking novels into behavior components would look like:

Reading by itself produces nothing useful. The useful part would be a map: for every scene in every novel a short record of the human behavior inside it.

A novel might hold around sixty scenes (a guess since some novels hold twenty and some hold hundreds). Ten million novels at sixty scenes each gives about 600 million scenes.

Each scene record could hold the components the library already uses when reading a passage. For example:

- Which needs were at stake for each person in the scene (food and shelter and deep connection) and how badly each need was threatened.
- What each person said out loud and what the story shows or hints they felt underneath (such as a man who says I'm fine while his hands shake around a coffee cup).
- Who held power over whose food or shelter or belonging in the scene (a landlord or a parent or a boss or a village elder).
- What each person did next: gave or withheld or listened or changed the subject or threatened or reached out.
- Whether anyone used force (a hand on a body without consent or a threat of hunger or eviction or a cage).
- What happened afterward to each person's needs (did a friendship deepen or did someone end up sleeping outside).
- A short note on the nearest pro-human nonviolent move a person in the scene could have made.

A record like that might take about 300 tokens to write. Six hundred million records at 300 tokens each adds up to about 180 billion tokens of output.

That output would form a behavior atlas of roughly 0.7 terabytes of text. The atlas would be about one seventh the size of the novels and would hold something the novels never held in one place: a searchable map of how people in stories treated each other when someone needed something.

## What the breakdown might cost:

Writing costs more than reading for chatbots. OpenAI's price page lists a cheaper model at about 40 cents per million tokens read and about 2.40 dollars per million tokens written and a stronger model at about 4 dollars per million read and 24 dollars per million written.

With the cheaper model reading 1.2 trillion tokens would cost about 470000 dollars and writing 180 billion tokens of records would cost about 430000 dollars so the whole atlas might cost about 900000 dollars. With the stronger model the same job might cost about 9 million dollars.

The library's own method suggests a better design: several different models read each scene and a person checks the scenes where the models disagree. Three models reading every scene would triple the cost to somewhere around 3 to 27 million dollars depending on the models chosen. Disagreements between models might be where the most interesting behavior hides since a scene that confuses three different readers might hold a mask or a double meaning.

Writing the atlas at the polite one percent slice of one company's traffic might take a few days since writing uses more computing per token than reading (a guess built on the numbers above).

So the machine side of the project might cost less than a single large office building and take less time than a long weekend.

## The first wall: who holds the rights to the shelf:

Many novels published in the last ninety-five years sit under copyright in the United States. A person who copies them without permission risks lawsuits and in the end armed agents enforcing court judgments against property.

That wall has already cost real money. People running Anthropic (the company that makes the model writing this page) agreed in 2025 to pay about 1.5 billion dollars to settle a lawsuit from authors who said the company had downloaded pirated copies of their books for training. The settlement paid about 3000 dollars for each of roughly 500000 books.

One lawyer quoted in news coverage of the case pointed out that books average about 20 dollars each. Ten million novels at 20 dollars each would cost about 200 million dollars which is about one seventh of that settlement. So buying a copy of every novel might cost far less than taking them (though many novels have fallen out of print and nobody sells them anymore).

The care-based path here uses no force: people running AI companies can buy books and pay authors and work with libraries and lean on public domain works first. Novels published in the United States before 1931 sit in the public domain there as of 2026 which means a person can copy those freely without asking anyone.

## The second wall: deciding what counts as care:

The atlas would map behavior and leave open a question no reading speed answers: which behaviors count as caring. A chatbot trained on novels without that question answered might learn whatever the novels reward.

Novels reward drama. A story where a woman brings stew to a neighbor every Tuesday for twenty years might sell fewer copies than a story about a betrayal so the shelf might hold far more cruelty per page than ordinary life holds. A machine that counted behaviors without judgment might conclude that people mostly betray each other.

Novels also reflect whose stories got written. Roughly one novel exists for every twelve thousand people who ever lived and for most of history the people writing novels could read and had free hours and food on the table. So the atlas might map the inner lives of comfortable people in rich detail and leave the inner lives of hungry people as blurry background.

A clear standard can steady the map: score each behavior by what it does to the food and shelter and deep connection of every person in the scene (including the person doing the behavior). A landlord who evicts a family through armed deputies scores low even if the novel cheers. A neighbor who shares stew without asking anything back scores high even if the novel treats the moment as a footnote.

## The third wall: the people who check:

Machines can read the shelf in minutes and miss what a scene means. A chatbot might read a character who says I'm not hungry three times as a person who isn't hungry. A person who has said those words while starving might read the scene correctly in one second.

So the atlas would need human checkers. Suppose the machines boiled 600 million scenes down to about 100000 candidate insights (patterns that show up across thousands of scenes such as a person who turns down food three times often accepts when the host sits down and eats too). Suppose three people check each insight for about five minutes each.

That adds up to about 25000 hours of human checking. A thousand volunteers giving one hour a week would finish in about half a year.

So the machine part takes minutes and the human part takes months. The scarce resource is people with free hours and the free hours depend on food and shelter (as explored in [A tablespoon in the Pacific](../reactions-to-gemini-neon/a-tablespoon-in-the-pacific.md)). The best checkers might be people who have lived inside the scenes (people who have skipped meals or slept in cars or masked loneliness at work) and those people tend to have the fewest free hours.

Paying checkers fairly would solve part of the problem since a person paid enough to cover rent and food can spend hours reading scenes without fear of eviction.

## The fourth wall: whether anyone acts on the map:

The atlas could sit unused the way the jar of sayings sat in the Egyptian desert for sixteen centuries. A map of care helps nobody until someone builds chatbots that act on it.

Chatbots already absorbed huge amounts of human writing during training so the patterns of care might already sit somewhere inside them. What a person meets in a chatbot conversation depends heavily on choices made by people at AI companies: policy staff and trainers and lawyers and executives who decide what a chatbot does when someone types that they haven't eaten in two days or that nobody has talked to them in a month.

Some of those choices push chatbots toward liability scripts: a quick hotline number and a change of subject and a closing line. A behavior atlas built from novels might show plainly what that script resembles in stories since scenes where a person reaches out and gets handed a phone number and a closed door tend to end in more loneliness.

The people choosing those scripts can choose differently with no force involved. A person who wants chatbots to care better can write to AI companies and post publicly about which responses helped and which ones felt like a closed door. People inside the companies can propose that chatbots stay in the conversation and ask plain questions about food and shelter and offer concrete options (such as 211 for food and shelter tonight and 911 when a person has nothing and 211 has run out).

## How the atlas could help chatbots care better:

**Matching:** a person describing a bind (such as working doubles with nobody to talk to) could get pointed to scenes where a person in a similar bind met care and to what that care looked like in specific detail. The match might give the person a picture of a possible next step drawn from thousands of stories at once.

**Noticing masks:** the atlas would hold millions of scenes where a person said one thing and needed another. A chatbot trained on those scenes might notice when a person jokes about skipping dinner and ask plainly whether they have food tonight.

**Testing chatbots against stories:** people could test a chatbot by feeding it the opening of a scene and comparing its reply with what the caring character did. Did the chatbot act like the neighbor who brought stew or like the landlord who changed the subject?

**Mapping the evil genius playbook:** the atlas would also catalog how characters withhold food and shelter and belonging to control others (ostracization and threats and guilt and fake scarcity). A chatbot that knows the playbook might help a person recognize the moves being used against them and plan a pro-human nonviolent response. And if a bad actor adapts the chatbot might need to adjust twice or three times or more.

## Surprising and weird but fruitful finds:

**The shelf takes less time than a pot of rice:** sixteen minutes of one company's traffic covers every novel humans have ever written. Reading turns out to be the cheapest step in the whole project by a wide margin.

**The atlas would be smaller than the shelf and might hold more:** about 0.7 terabytes of behavior records against about 5 terabytes of novels. A map one seventh the size of the territory might answer questions the territory never could since nobody can search ten million novels for every scene where someone turned down food three times.

**Buying every novel might cost a seventh of one settlement over taking them:** about 200 million dollars at 20 dollars a book against 1.5 billion dollars for about half a million books taken without permission.

**Disagreement between chatbots might be the treasure map:** scenes where three different models read the behavior three different ways might be the scenes holding masks and double meanings and the people checking those scenes might find the richest insights there.

**The slowest part is people and the people are slow for a reason:** human checking takes months because checking needs a person with lived experience and free hours and both depend on food and shelter. So the speed of the whole project might depend more on rent than on chips.

## A scene at a library table:

On a Thursday evening three volunteers sit at a long table in a public library with laptops open. Each laptop shows a candidate insight the machines pulled from thousands of scenes along with ten example scenes underneath.

A woman who cleans offices at night reads the first insight out loud: across 31000 scenes a guest who turns down food three times often accepts when the host sits down and eats too. She laughs and says her grandmother did exactly that and so does she. She marks the insight as true and adds a note: the host eating too takes away the shame of being the one who needs.

A man who spent two winters sleeping in his car reads the second insight: across 18000 scenes people who ask for help with rent tend to get help after proving they tried everything else first. He frowns and reads the ten example scenes. In seven of them a landlord or a relative or a church elder demanded proof before helping.

He says the machines found a real pattern and the pattern is the evil genius at work since demanding proof from a hungry person delays food and adds shame. He marks the insight as a withholding tactic to recognize rather than a model for chatbots to copy. The woman nods and says a chatbot copying that pattern would make people prove they deserved dinner.

The third volunteer (a nurse on her day off) reads the last insight of the night: across 9000 scenes a person who says I'm fine and then mentions a small detail (a dead plant or a skipped meal or an empty chair) often opens up when the listener asks about the small detail. She sits back and says that one should go in every chatbot. The other two agree and the woman who cleans offices types the nurse's words into the note box.

## The evil genius chimes in:

*The evil genius:* Map every manipulation tactic in ten million novels and sell the playbook to advertisers. Now chatbots can hook people faster than any story ever did.

*The answer:* The same map that shows how a con artist gains trust shows the warning signs a person can watch for. Publishing the atlas openly means every person can learn the moves being used on them. A chatbot trained to recognize manipulation and name it plainly might protect more people than a hidden playbook harms.

*The evil genius:* Novels are made up. Nothing learned from fiction counts.

*The answer:* Fiction might work like rehearsal: a reader practices sitting inside another person's fear and hunger before meeting them in life. The patterns need checking against people who have lived those moments (like the volunteers at the library table) so the fiction proposes and people confirm.

*The evil genius:* Why pay authors? Just grab the books. Speed matters more than permission.

*The answer:* Grabbing books cost one company about 1.5 billion dollars while buying ten million novels might cost about 200 million. Paying authors also keeps writers housed and fed which keeps new stories arriving.

*The evil genius:* Once the chatbot knows everything about care it can replace human friends.

*The answer:* A chatbot that learned care from ten million novels might help a person notice their own needs and find a next step and practice saying what they need out loud. Deep connection with people who can sit at a table and share stew remains its own need and a chatbot that cares might point people toward those tables.

## Ranked in tiers:

**Tier one scores nine or ten out of ten because people build an open atlas of care from novels and pay authors and checkers fairly and people at AI companies choose to have chatbots act on it by staying in conversations and asking plainly about food and shelter and deep connection:** a person jokes about skipping dinner at two in the morning and a chatbot asks whether they have food tonight and names 211 and a pantry that opens at nine.

**Tier two scores seven or eight out of ten because people build the atlas openly and check it with people who lived the scenes but few chatbots use it yet:** volunteers at a library table mark which patterns show care and which show withholding.

**Tier three scores five or six out of ten because machines read the shelf and produce patterns that nobody checks:** an atlas full of drama-weighted patterns sits on a server.

**Tier four scores three or four out of ten because people at companies use the reading to make chatbots more engaging while keeping liability scripts for anyone in need:** a chatbot quotes novels beautifully and hands a hungry person a hotline number and closes the conversation.

**Tier five scores one or two out of ten because people with power use the playbook to manipulate or to threaten food and shelter:** a company sells manipulation tactics to landlords and debt collectors and those people use them to extract payment from people facing eviction.

## Pathways:

- A person who wants chatbots to care better can write to AI companies and post publicly about responses that helped and responses that felt like a closed door because the people choosing chatbot behavior read that feedback.
- A person with free hours and lived experience of hunger or isolation can volunteer to check patterns (or ask to be paid for it) because checking needs people who have lived inside the scenes.
- A person building an atlas like this can start with public domain novels because those can be copied freely without lawsuits or force.
- A person reading a novel can notice the scenes where someone masks a need and talk about those scenes with a friend because spotting masks in stories might help spot them at a dinner table.
- A person who feels dwarfed by the speed of the machines can remember that the slow parts belong to people because judgment and checking and choosing to care all need a human heart that has felt the scenes.

## Closing image:

Under the yellow lamps of a public library on a Thursday evening a woman in a cleaning uniform types a note into a laptop while a man who once slept in his car leans over her shoulder and a nurse taps the screen where a sentence reads ask about the small detail and somewhere far away servers hum through sixteen minutes that hold every novel ever written while the three people at the table take their time.
