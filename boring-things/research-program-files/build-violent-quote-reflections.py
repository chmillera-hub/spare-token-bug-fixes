"""Builds 1-research-click-here-first/book-quote-selections/violent-quote-reflections-so-far.md
from the "More lenses on one quote" sections of the AI research library pages that focus on
violent quotes. Add a new (page, book) pair to PAGES after each violent-quote run, then rerun."""
import os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '1-research-click-here-first')
LIB = os.path.join(ROOT, 'ai-research-library', 'opus-5.5')
OUT = os.path.join(ROOT, 'book-quote-selections', 'violent-quote-reflections-so-far.md')
PAGES = [
    ('the-merchant-of-venice-hath-not-a-jew-eyes.md', 'The Merchant of Venice, by William Shakespeare'),
    ('wuthering-heights-pay-hindley-back.md', 'Wuthering Heights, by Emily Brontë'),
    ('frankenstein-the-reward-of-my-benevolence.md', 'Frankenstein, by Mary Shelley'),
    ('macbeth-i-must-also-feel-it-as-a-man.md', 'Macbeth, by William Shakespeare'),
    ('king-lear-each-man-have-enough.md', 'King Lear, by William Shakespeare'),
    ('jane-eyre-a-discord-in-gateshead-hall.md', 'Jane Eyre, by Charlotte Brontë'),
    ('les-miserables-my-hair-will-grow-again.md', 'Les Misérables, by Victor Hugo'),
    ('oliver-twist-a-long-grace-over-the-short-commons.md', 'Oliver Twist, by Charles Dickens'),
    ('uncle-toms-cabin-hunter-and-catcher-for-other-folks.md', "Uncle Tom's Cabin, by Harriet Beecher Stowe"),
    ('great-expectations-glad-you-enjoy-it.md', 'Great Expectations, by Charles Dickens'),
    ('dracula-a-stranger-in-a-strange-land.md', 'Dracula, by Bram Stoker'),
    ('hamlet-there-is-rosemary-for-remembrance.md', 'Hamlet, by William Shakespeare'),
    ('les-miserables-the-child-was-not-afraid.md', 'Les Misérables, by Victor Hugo'),
    ('othello-sing-willow-willow-willow.md', 'Othello, by William Shakespeare'),
    ('king-richard-iii-if-sorrow-can-admit-society.md', 'King Richard III, by William Shakespeare'),
    ('bleak-house-move-on.md', 'Bleak House, by Charles Dickens'),
    ('black-beauty-never-bite-or-kick-even-in-play.md', 'Black Beauty, by Anna Sewell'),
    ('the-jungle-their-home.md', 'The Jungle, by Upton Sinclair'),
    ('coriolanus-in-hunger-for-bread.md', 'Coriolanus, by William Shakespeare'),
    ('julius-caesar-the-suburbs-of-your-good-pleasure.md', 'Julius Caesar, by William Shakespeare'),
    ('king-henry-vi-part-2-famine-and-no-other-hath-slain-me.md', 'King Henry VI, Part 2, by William Shakespeare'),
    ('king-henry-vi-part-3-poor-harmless-lambs.md', 'King Henry VI, Part 3, by William Shakespeare'),
    ('timon-of-athens-mouth-friends.md', 'Timon of Athens, by William Shakespeare'),
    ('the-tempest-the-isle-is-full-of-noises.md', 'The Tempest, by William Shakespeare'),
    ('king-henry-v-for-pax-of-little-price.md', 'King Henry V, by William Shakespeare'),
    ('romeo-and-juliet-hang-beg-starve-die-in-the-streets.md', 'Romeo and Juliet, by William Shakespeare'),
    ('the-taming-of-the-shrew-starved-for-meat.md', 'The Taming of the Shrew, by William Shakespeare'),
    ('north-and-south-if-neighbours-doesnt-see-after-neighbours.md', 'North and South, by Elizabeth Gaskell'),
    ('mary-barton-we-donnot-want-dainties-we-want-bellyfuls.md', 'Mary Barton, by Elizabeth Gaskell'),
    ('little-dorrit-i-have-a-light-hand.md', 'Little Dorrit, by Charles Dickens'),
    ('david-copperfield-i-should-wash-him.md', 'David Copperfield, by Charles Dickens'),
    ('the-prince-and-the-pauper-his-empty-grandeurs.md', 'The Prince and the Pauper, by Mark Twain'),
    ('oliver-twist-stop-before-you-spill-my-blood.md', 'Oliver Twist, by Charles Dickens'),
    ('frankenstein-each-beast-have-his-mate.md', 'Frankenstein, by Mary Shelley'),
    ('wuthering-heights-he-stayed-to-hear-no-further.md', 'Wuthering Heights, by Emily Brontë'),
    ('jane-eyre-i-care-for-myself.md', 'Jane Eyre, by Charlotte Brontë'),
    ('king-john-have-you-the-heart.md', 'King John, by William Shakespeare'),
    ('macbeth-the-vile-blows-and-buffets-of-the-world.md', 'Macbeth, by William Shakespeare'),
    ('cymbeline-here-is-money-for-my-meat.md', 'Cymbeline, by William Shakespeare'),
    ('king-richard-ii-a-strange-brooch-in-this-all-hating-world.md', 'King Richard II, by William Shakespeare'),
    ('les-miserables-in-the-elephant.md', 'Les Misérables, by Victor Hugo'),
    ('bleak-house-why-i-give-it-her.md', 'Bleak House, by Charles Dickens'),
    ('troilus-and-cressida-alms-for-oblivion.md', 'Troilus and Cressida, by William Shakespeare'),
]
readme = open(os.path.join(LIB, 'README.md'), encoding='utf-8').read()
out = ["# Violent quote reflections so far\n",
       "This file keeps track of the violent-quote reflections in the AI research library, which began on 16 December 2026 at the author's request. Each section takes a quote from a public domain book that shows physical violence, someone deprived of food or shelter, or someone treated as less than human, names the harm plainly, traces where the violence grew from and processes it through a radically nonviolent, pro-human approach. Each also holds a conversation between an invented evil genius, who dresses the violence in polite words and hollow threats, and an invented speaker, who names the harm and then stays with the pain, abandonment and isolation underneath and how a person can process them. The newest reflections are at the bottom, and each heading matches the page title in the library's README.\n"]
for n, (f, book) in enumerate(PAGES, 1):
    title = re.search(r'- \[([^\]]+)\]\(' + re.escape(f) + r'\)', readme).group(1)
    s = open(os.path.join(LIB, f), encoding='utf-8').read()
    i = s.find('## More lenses on one quote:')
    m = re.search(r'^Source: |^## ', s[i + 5:], re.M)
    sec = s[i:i + 5 + m.start()].replace('## More lenses on one quote:', '').strip()
    out.append(f"## {n}. {title}:\n\n{book}. The full page is [{f}](../ai-research-library/opus-5.5/{f}).\n\n{sec}\n")
open(OUT, 'w', encoding='utf-8').write('\n'.join(out))
print('wrote', OUT)
