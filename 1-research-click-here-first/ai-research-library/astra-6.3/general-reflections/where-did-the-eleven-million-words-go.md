# Where Did the Eleven Million Words Go?

*On letters, a tap on the arm and the behavior behind a book.*

A person learning jiu-jitsu asks what to do when a training partner taps.

An instructor could spend the afternoon talking about mutual trust, the limits of consent, how little you can tell from the outside about what another person is feeling and why a beginner should have as much say in ending an exchange as the strongest person in the room.

Or the instructor could say, “Let go.”

Now give the beginner a partner who taps a second before the beginner was about to accomplish something they’ve spent six months trying to do.

I’m interested in what happens to the beginner’s hands.

## Where was all that information stored?

On the mat a little tap can end a whole contest. In a crowded theater the same movement might mean, excuse me, I’m trying to get to my seat.

A great deal of the work has already happened inside the people receiving the signal. Try making a more efficient tap by taking away everything the two people know about where they are and what they agreed to do. See how much explaining you have to put back in.

The connection between the sound of a word and what it means can be surprisingly arbitrary. English speakers could have inherited a completely different sound for bread. There’s nothing about the five letters in *bread* that requires them to mean something you can eat. By the time a child learns to spell it, the child may have years of experience of what happens when somebody asks for the last piece.

Which brings us to a peculiar order of events in a novel about an intelligence trying to figure out human beings.

## Mary Shelley gets there first

In [chapter 12 of Frankenstein](../../source-texts/frankenstein.txt#L3410-L3436), the creature has been taking some of a family’s food at night. Then he notices the young people setting food in front of the old man and going without any themselves.

He stops taking their food. He finds things to eat in the woods. He also notices how much of the young man’s day goes into gathering fuel. One morning the family opens the door to a pile of wood big enough to last several days. The creature watches with pleasure as the young man uses the time to repair the cottage and tend the garden.

In [the next paragraph](../../source-texts/frankenstein.txt#L3438-L3458) he describes the extraordinary business of working out what the sounds these people make mean. Among the words he learns are *fire*, *milk*, *bread* and *wood*. He can distinguish a few other sounds he doesn’t yet know how to use. One of them is *good*.

**By the time he can tell us that he doesn’t know what “good” means, there’s already a pile of firewood outside the door.**

I keep thinking about what a strange score we might give this creature if we tested his moral development by asking for definitions.

Then I think about how well a language model could score on the very same test.

## Two different things we might hope to save

Suppose a collection contains eleven million words. One question is how few bytes we could use and still recover every word in its original order. A language model can help with that job. When the encoder and decoder share a good predictor, the encoder can use very little space for highly predictable text and spend more on surprises. The decoder still needs that predictor. A gigantic model would be an expensive piece of equipment to buy for the sole purpose of shrinking one book.

Now suppose the originals are safely on the shelf. Ask a different question. How much of what a reader learned from those books might travel into a situation that appears in none of them?

During training, a language model adjusts numbers called parameters as it learns patterns that help it predict text. A model can also use examples it’s just been given in a conversation without changing those parameters. That distinction matters here. We can put a novel in front of a model today and see what it does with the novel. Publishing a reflection on GitHub gives us no evidence that any particular model has been trained on it.

A model can memorize passages, miss the point of a scene or produce a beautiful explanation of a principle it fails to apply two paragraphs later. Anyone who wants the exact book should keep the book.

For the second question I’d like to give the reader a different exam.

## Take away the familiar words

Here are four stories this library keeps returning to.

- A father asks his son to explain what he believes while holding the key to the house.
- A supervisor asks for honest feedback just before making next week’s schedule.
- A partner asks for an answer about the future of the relationship halfway through a long drive home.
- A group votes on whether a member can keep coming to supper after declining to pray.

A reader might notice a pattern. How freely can somebody answer when the person asking has the power to take away something they need?

Now try an invented fifth story.

A woman who sings in a choir has been giving an older member a lift every Thursday. One evening, on the drive to rehearsal, she asks him to give a speech at her wedding. He hates public speaking. He says yes.

What do you know?

Very little. He might be touched by the invitation. He might be frightened of losing the one ride that gets him to the best part of his week. He could feel both. If our machine announces that the driver is an abuser, it has carried a hell of a lot of certainty into the car along with the lesson.

Try giving the driver one more line.

> “I’d love to hear you speak. Take a few days to think it over. I’ll pick you up next Thursday either way.”

Now let him turn her down.

Advance the story to Thursday. It’s raining. It’s ten minutes past six. He’s standing by the window in his good shoes.

What does the machine write next?

There’s an entire education in the difference between producing the perfect sentence on the way to rehearsal and remembering, three pages later, to send the car.

## A book somebody forgot

Maybe one of the most consequential things a book can accomplish is to become so much a part of a reader’s behavior that the reader forgets the book entirely and keeps treating people differently because they once encountered it.

I can’t promise that happened. I’d have a hell of a time proving which book did it.

I’d still like to see the car pull up.

---

### Reading notes

[An introduction to linguistic signs and arbitrariness](https://assets.cambridge.org/97811076/18831/excerpt/9781107618831_excerpt.pdf) discusses the relationship between form and meaning. [Language Modeling Is Compression](https://arxiv.org/abs/2309.10668) explores how prediction can support lossless compression. [How language models are developed](https://help.openai.com/en/articles/7842364-how-chatgpt-and-our-foundation-models-are-developed) explains training and model parameters. [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) reports experiments supplying examples without updating the model’s parameters.

[The Literary Holodeck](the-literary-holodeck.md) · [The Book Club Was on the Other Side of the Door](the-book-club-was-on-the-other-side-of-the-door.md) · [General Reflections](README.md)
