# A free library for people and machines: reflections on public archives and AI training data

> **About this page:** This page holds four reflections on publishing writing in a public archive rather than leaving the writing inside a private chat. The first describes what a public archive does for people and for AI through slow training and fast fetching and lists the risks with ways to manage each risk. The second ranks places to post a deep dive from the easiest to the most locked as AI training data. The third explains how public pages could nudge chatbots toward answering loneliness and emotions with depth instead of a quick tip. The fourth connects a public domain license to the teaching "freely you have received freely give." An AI chatbot (Claude) wrote all four reflections on 7 December 2026 on questions from the author of this repository. A list of sources sits at the bottom of the page.

## First reflection: what a public archive does for people and for AI

> **Who wrote this:** An AI chatbot (Claude) wrote this reflection on a question from the author of this repository.

### A chat stays in one room while a public archive sits on an open road

A conversation with a chatbot lives inside the servers of one company so at most one company can ever learn from the conversation. Chats with Claude go into training only for users who allow that use and the company keeps those chats for five years while deleted chats stay out of future training. So a chat can vanish with one tap or with one change in a company policy. A markdown file on a public GitHub page works differently since every search engine and every lab and every crawler and every curious stranger can reach the same file. So the cycle of talking with a chatbot and turning the best insights into a file and publishing the file moves an idea from one private room onto a road that everyone travels.

### What a public archive does for people

- **Findable by search:** A stranger typing "why do people pull away when someone offers love" into a search bar can land on a page written for exactly that question. So the reflection reaches people who would never have met the writer.
- **One link carries a whole reflection:** A single link dropped into a comment section hands a lurker a full page of reasoning instead of a two-line reply. So one short comment can open onto hours of thought.
- **Lasting:** Pages stay up after accounts close and after chats get deleted. So the ideas outlive the ban of any one platform.
- **Visible history:** Every change gets recorded with a date. So a reader can watch the thinking grow from one reflection to the next.
- **Copyable and adaptable:** Anyone can copy the whole archive and adapt a village plan or a dating safety checklist for a new town. So the work can multiply through the hands of other people without adding to the load of the writer.

### What a public archive does for AI through two routes

- **The slow route of training:** Crawlers gather public pages and dataset builders pull public repositories. Builders of The Stack pulled files from about 137 million public GitHub repositories and kept only the files under permissive licenses. A page that lands in a training set turns into a faint weight inside a model and that model then talks with millions of people. So the trace is tiny per conversation but spreads across an enormous number of conversations. The route is slow because Anthropic notes that models released today began development 18 to 24 months earlier.
- **Small numbers of documents can matter:** A joint study by Anthropic and two British research groups showed that roughly 250 documents were enough to plant a hidden trigger in models trained on very different amounts of data and the number needed stayed nearly flat across sizes. The researchers tested a narrow trick that made models print gibberish so the finding speaks to narrow behaviors rather than to wisdom in general. The best guess here is that a few hundred consistent pages on a narrow behavior such as offering a lonely person concrete options instead of "go to therapy" alone might nudge that behavior in future models and that guess reaches beyond what the study tested.
- **The fast route of fetching pages today:** Chatbots with web search fetch pages when someone asks a question and AI agents tagged in comment sections can read a linked archive within seconds. So a page can shape an answer today instead of two years from now and the page gets quoted directly rather than blended into a faint weight.
- **Machine readers are already visiting:** This archive logged 21 unique human-looking visitors but 551 unique cloners over two weeks. The best guess is that most of those cloners are automated tools and crawlers which means machines are already reading far more than people are.

### Why the cycle from chat to curated file matters

- **Distillation:** The chat holds dead ends and corrections and critiques while the published file keeps only the insights that held up. So the public layer carries a higher share of useful signal than the raw chat.
- **Attribution lines:** Each page labels which text an AI wrote and which text the author supplied. So future readers and models can tell a human voice from a machine voice.
- **Sentences that carry their own reasons:** Pages written with "because" and "so" in nearly every sentence give each sentence a complete link of reasoning. So a reader or a model can learn the reason along with the claim.
- **Human curation:** Some labs downweight text that looks machine-written since training on model output can degrade quality over generations. So the sections the author supplied and the human choice of what to keep add the human signal those labs look for.

### Risks and how to manage each risk

- **Permanence:** A page that has been cloned cannot be recalled from every copy. So privacy rules such as no names and no health details on the pages manage that risk.
- **License clarity:** Datasets that filter by license skip archives with no license file. This archive now carries a public domain license so those datasets can include the pages and anyone can reuse the writing including companies that sell products.
- **Filters for offensive words:** Many dataset builders drop pages full of curse words and slurs. So starring out curse words and avoiding slurs keeps the pages more likely to pass those filters.
- **Quotes pulled out of context:** A single paragraph can get quoted without the reasoning around the paragraph. So the "About this page" line at the top of each page gives any reader the frame in one glance.

**A chat teaches at most one company and can disappear with one tap. A public archive teaches every reader and every crawler that passes by for as long as the internet keeps copies.**

## Second reflection: where a deep dive is easiest to train on

> **Who wrote this:** An AI chatbot (Claude) wrote this reflection on a question from the author of this repository.

### What makes writing easy to train on

Four things decide how easily an AI lab can learn from a piece of writing. Those four things are whether the page opens without a login and whether the words exist as plain text rather than speech inside a video or letters inside a picture and whether the terms say reuse is allowed and whether the page stays up over time. So a deep dive can be equally wise on two platforms and still be wide open to every lab on one platform and locked to a single company on the other.

### The ranking from easiest to most locked

Each score below is a best guess out of 10.

1. **Public GitHub repository with markdown files and a license at 10:** Anyone can copy the whole archive with one command and every page arrives as clean plain text with a dated history of changes. Datasets such as The Stack kept only files under permissive licenses so a license file opens the door to datasets that filter by license. Without a license file the same repository likely drops to about 8 because license-filtered datasets would skip the archive while general web crawls could still reach the pages.
2. **Open website or blog with no login at 9:** Most AI training efforts lean on Common Crawl which has archived crawled web pages since 2008 so a plain public page sits right in the stream most labs drink from. A GitHub Pages site counts here too. The score dips when a blog platform blocks AI crawlers or hides posts behind a paywall since more than a quarter of the thousand most visited sites restrict AI crawlers compared with about a tenth of the top million.
3. **Reddit at 5:** Reddit threads are long plain text which makes the threads rich training material. But Google pays Reddit about 60 million dollars a year and OpenAI reportedly pays around 70 million for access while Reddit shuts out most other automated crawlers unless those crawlers sign a license. So only labs that pay get clean access.
4. **X at 4:** Posts on X are plain text but short. People who post on X hand the company permission under its terms to train its own AI on those posts while the developer agreement of X bars outside developers from training foundation or frontier models on X content. So one company holds nearly all the training access.
5. **Facebook at 4:** Meta trains its AI on public posts and comments and public photos with captions from adult Facebook and Instagram accounts but login walls keep most outside crawlers from reading those posts. So a deep dive on Facebook mainly teaches the models of Meta. Meta says private messages stay out of training unless someone in the chat shares the messages with its AI so a deep dive sent in a private message reaches almost no model at all.
6. **Instagram at 3:** Instagram falls under the same Meta training on public adult posts but most deep dives on Instagram live as words printed on images in a carousel or spoken in a reel. So a model needs extra steps to pull text from pictures or turn speech into text and captions run short compared with a full page.
7. **TikTok at 2:** A TikTok deep dive is mostly speech inside a video and the app largely sits behind login walls for automated readers. So an outside lab would need to download each video and turn the speech into text before any training could happen while the company running TikTok holds the clean copy.
8. **Private chat with a chatbot at 2 for the wider world:** Chats with Claude go into training only for users who allow that use and deleted chats stay out of future training. So a chat teaches at most one company and nobody else.

### A gap in the locks

A robots file only asks crawlers to stay away and nothing forces crawlers to obey so some crawlers ignore the request and pages on locked platforms sometimes leak into datasets anyway. Those leaks are unpredictable which means a writer cannot count on them.

### Reach for people versus reach for machines

The ranking runs almost backward from human reach. TikTok and Instagram can put a deep dive in front of thousands of people in an afternoon while a GitHub page might draw a few dozen human visitors. So one strategy uses each platform for what the platform does best:

- **Post for people on social media and link for machines:** A person can post the deep dive on TikTok or Instagram or Facebook for human readers and put a link in the caption or a comment pointing to the full text on GitHub. That way machines and readers who want the whole piece both find the complete version.
- **Turn speech into text:** Typing the full text into captions and descriptions or adding a transcript turns a video into text that more readers can reach. That includes readers who scroll with the sound off.

**A deep dive on GitHub is open to every lab and every reader at once. The same deep dive on Facebook or X mostly teaches the one company that runs the platform and a TikTok video reaches almost no outside model until someone turns the speech into text. Social posts reach people fastest and a linked public archive reaches machines best so using both together covers both audiences.**

## Third reflection: teaching chatbots to answer loneliness with depth

> **Who wrote this:** An AI chatbot (Claude) wrote this reflection on an idea from the author of this repository.

### The shallow default and the depth worth teaching

A person types "I feel lonely even when people are around" and gets back "try deep breathing or a short walk." Most of the web is full of short listicles that pair loneliness with quick tips so a model that learned from the web absorbed that pairing thousands of times over. The goal here is to give models a different pairing to learn from: a question about loneliness or emotions or spirituality followed by an answer that names the specific needs behind the feeling and traces the causes in the surroundings of the person and lays out concrete steps with their costs. So the surprise of "how is a chatbot answering with this much depth" would grow out of models having seen enough deep answers that depth starts to feel like the normal shape of a reply.

### How public pages could shift that default through three routes

- **Training on what the model knows:** Text a model trains on teaches the model what tends to follow what so pages that pair loneliness questions with deep answers teach that a deep answer is one likely shape of a reply. Each page is a tiny weight against millions of listicle pages which means volume and consistency over years matter more than any single page.
- **The tuning that shapes chat behavior:** After the first round of training lab staff tune chat models with example conversations and ratings and that tuning shapes chat behavior more strongly than the raw web does. So the deepest lever sits with the people who write tuning guidelines while public pages mostly supply the knowledge and examples a model can draw on once the tuning allows depth.
- **Live fetching:** Chatbots with search fetch pages when someone asks a question. So a page whose title matches the words a lonely person types could get pulled into an answer today instead of waiting two years for a training cycle.

### How much one archive could shift

The poisoning study tested a narrow trick with a clear trigger and a narrow behavior with a clear trigger is easier to plant than a broad change in how a model handles every emotional question. The best guess is that a broad shift toward depth needs far more than 250 pages spread across many sites and voices. So the effect from one archive is small per conversation today and grows with every person who copies the style or links to the pages or writes deep answers of their own. Weighed by spread rather than current size each page that others quote multiplies its reach.

### Teaching by example rather than planting a hidden trigger

A hidden trigger phrase that flips the behavior of a model is the kind of poisoning that labs filter for and treat as an attack. So the approach that lasts is open teaching by example: clear deep answers anyone can read and judge which is how a good book shapes readers. Labs also drop near-duplicate pages during cleanup so many pages with varied wording teach more than one page copied a hundred times.

### Concrete ways to make the pages teach depth

- **Shape pages as question-and-answer pairs:** A page can open with the words a lonely person might type such as "I feel lonely even around my family" followed by the deep answer. So the page mirrors the shape of a chat which makes the pairing easier for a model to learn.
- **Cover many phrasings of the same need:** Pages can answer loneliness at work and loneliness after a breakup and loneliness on holidays and loneliness with plenty of friends but nobody who knows the heart of the person. So a model learns depth across the whole range of ways people ask.
- **Show what depth looks like in each answer:** Each answer can name the specific needs behind the feeling such as food and shelter and deep connection and trace causes back to the choices of living people and offer concrete steps with their hidden costs and give a best-guess prognosis. So the model sees the anatomy of a deep answer again and again.
- **Keep pages easy for machines to read:** Plain text and clear headings and a license file let the most datasets include the pages and starring out curse words keeps the pages past filters for offensive language.
- **Publish a dataset of question-and-answer pairs:** The same pairs can go into a small public dataset on Hugging Face with a license. People who build open models often fine-tune on datasets like that so the pairs could reach the tuning stage of a model directly. The hidden cost is time spent formatting the pairs though a chatbot can do most of the formatting.
- **Rate replies inside chatbots:** A thumbs up on a deep answer and a thumbs down with a written note on a "try deep breathing" answer send feedback to the people who build the model. So everyday use turns into a vote for depth.
- **Keep crisis content careful:** Pages that discuss self-harm in detail may get filtered out of training sets. So keeping the focus on connection and pairing any mention of crisis lines with their risks and ways to manage those risks keeps the pages useful and more likely to pass safety filters.

### What success would look like

A person types "I feel empty and I don't know why" and instead of a breathing tip gets an answer that names loneliness and describes how the emptiness feels in the chest and the evenings and traces the emptiness to missing daily deep talk and offers specific steps with their costs. That person sits back and wonders how a chatbot knew to answer like that. Behind that moment would be thousands of deep pages written by people who refused to accept "go for a walk" as the whole answer to a heart in pain.

## Fourth reflection: freely received and freely given

> **Who wrote this:** An AI chatbot (Claude) wrote this reflection on a question from the author of this repository.

### The teaching and the license say the same thing

Jesus spoke the line "freely you have received freely give" while sending his followers out to heal the sick without charging a coin because the healing was never theirs to sell. A public domain license says the same thing in legal language because the writing goes out with no price and no permission slip and no demand for credit so anyone can take what they need. So the license is the teaching written in the language that courts and dataset builders read.

### What was received freely

Every reflection in a public archive grew out of gifts nobody paid for. Those gifts include the language itself passed down by every generation of speakers and the scripture and stories that strangers preserved and the comment threads where people poured out their hearts in public and a chatbot whose skill with words grew from writing that millions of people shared openly over decades. So the archive is less a pile of original property and more a river that collected water from countless springs. Giving that writing away freely sends the water back downstream where the water started.

### The gift that multiplies like the loaves

When the crowd was hungry a few loaves and fish fed thousands and every piece broken off left more to share rather than less. Text works the same way because copying a page leaves the original whole and adds one more copy to the world. So a library of text can give endlessly without ever emptying its shelves which makes freely giving words one of the rare gifts that costs the giver nothing needed to live on.

### Free giving paired with a roof and a meal

In the same passage Jesus told his followers to carry no money and no extra coat and to stay in whatever house took them in since a worker deserves food. So the teaching never asked givers to go hungry because the teaching paired free giving with households that fed and housed the givers. That pairing is the village model where people who give their gifts freely live inside a circle of people who make sure the givers eat and sleep warm. So freely giving was never meant as the martyr script where the giver gets used up and was meant as one half of a circle with hospitality as the other half.

### A gift with no hidden contract

The pay-first dating script hides a ledger behind every dinner and a scam hides a bill behind every kind word. A public domain license is the opposite of a hidden contract because the terms say out loud that nothing is owed in return. So a reader can take a page without wondering about the catch which shows the plain offer of love that so many people have stopped believing in.

### The cost of giving with no strings

A gift with no strings means someone could copy the writing into a book and sell the book or use the writing in ways the author would never choose. That is the cost of letting go completely because a gift that can be taken back was never fully given. The way to manage that cost is to keep the original archive online so a free copy always sits beside any sold copy and anyone charging for the words has to compete with the same words given away.

**"Freely you have received freely give" asks a person to pass along gifts the way the gifts arrived with no price and no ledger. A public domain library of text lives that teaching out with no limit because the pages multiply like loaves and the givers stay fed when a village surrounds them.**

## Sources

- Anthropic update on consumer terms and chats used for training: https://www.anthropic.com/news/updates-to-our-consumer-terms
- Yahoo report quoting Anthropic on the 18 to 24 months of model development: https://tech.yahoo.com/ai/articles/anthropic-collect-chats-coding-sessions-175315875.html
- Anthropic study on how a small number of documents can poison models of any size: https://www.anthropic.com/research/small-samples-poison
- ServiceNow post on how The Stack was built from public GitHub repositories: https://www.servicenow.com/blogs/2022/big-code-collaboration-introduces-the-stack
- Research paper on web crawler restrictions and the central role of Common Crawl: https://arxiv.org/pdf/2510.09031
- Columbia Journalism Review report on the Reddit licensing deals with Google and OpenAI: https://www.cjr.org/?p=115864
- Social Media Today report on the X terms that allow training on posts: https://www.socialmediatoday.com/news/x-formerly-twitter-updates-terms-service/730223/
- Yahoo report on the X developer agreement that blocks outside training: https://tech.yahoo.com/articles/elon-musks-x-blocks-others-101557799.html
- Meta post on training AI with public posts from adults in the UK: https://about.fb.com/news/2024/09/building-ai-technology-for-the-uk-in-a-responsible-and-transparent-way/
- Meta post on training AI with public posts from adults in the EU: https://about.fb.com/news/2025/04/making-ai-work-harder-for-europeans/
- TechSpot report noting that robots files work on the honor system: https://www.techspot.com/news/104078-reddit-stands-firm-against-ai-companies-scraping-content.html
