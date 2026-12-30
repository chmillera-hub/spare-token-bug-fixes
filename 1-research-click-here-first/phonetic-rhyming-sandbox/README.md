# Phonetic rhyming sandbox

This folder holds a program for a web browser that spells each word by the sounds a listener hears instead of by ordinary letters (for example bike is spelled b-eye-k and cake is spelled k-ay-k) and then lets a player swap one sound at a time to hunt for words that sound alike. The author of this repository came up with the idea of spelling words by sound and an AI chatbot (Claude) wrote the program in late August 2026 and no other person has rechecked the program.

## Play the program

Tap this address on a phone or a computer to play because the program needs no download and no account: https://chmillera-hub.github.io/spare-token-bug-fixes/1-research-click-here-first/phonetic-rhyming-sandbox/sandbox.html

## How the program works

- The program deals a hand of 10 sound cards with 3 to 5 vowel sounds among the 10 cards and a real word always hides inside the hand because the program builds each hand around one word from a list of 147 words.
- The player drags cards into a build row in the order the sounds are spoken (or taps a card to drop the card into the next open slot) and then types the spelled word and presses the button named Lock it in.
- The locked word moves up to the row named Original Word and a button copies the word down to the row named Rhyme Sandbox so the player can change one sound at a time and listen in the mind for a new word (for example changing the b in b-eye-k to h gives h-eye-k which spells hike).
- Each card in the two word rows has arrow buttons that step through the 8 sound families and a list of the sounds inside the chosen family so the player can tap a new sound into place.
- A button named Save this rhyme keeps each pair of words in a list named Discovered Rhymes and a second button copies the whole list as plain text.
- A menu holds four ready-made example words (boat and cake and time and sheep) so a player can start from a known word without dealing a hand.
- Each card shows the sound in large letters with a short example word underneath (for example the card eye carries the example word pyre) so a player knows which sound the card stands for.
- Cards move with a mouse on a computer or with a finger on a touch screen because the program was built for both.

## The 41 sounds in 8 families

The program colors each card by the family of the sound and the families follow how the mouth and throat make each sound.

- Consonants 1 sit on red cards with a pink background and are voiced plosives which means sounds where the throat buzzes while the air is stopped and then let go with a pop: b and d and g and w and qu.
- Consonants 2 sit on orange cards with a cream background and are voiced fricatives which means sounds where the throat buzzes while air pushes through a narrow gap: j and v and z and zh (the sound in garage) and TH (the sound in this) and l and r and yh (the sound in yarn).
- Consonants 3 sit on green cards and are nasal sounds which means sounds hummed through the nose: m and n and ng (the sound in pang).
- Consonants 4 sit on red cards with a white background and are airy plosives which means popping sounds made with breath alone and no throat buzz: p and t and k and h.
- Consonants 5 sit on orange cards with a white background and are airy fricatives which means hissing sounds made with breath alone and no throat buzz: f and th (the sound in think) and s and sh and ch.
- Vowels 1 sit on purple cards and are the vowels the program's color key calls open: ah (plot) and uh (pup) and aw (palm) and ay (play) and a (path).
- Vowels 2 sit on teal cards and are the vowels the program's color key calls medium: eh (pen) and ih (pinch) and ee (peace) and eye (pyre) and air (parrot).
- Vowels 3 sit on blue cards and are the vowels the program's color key calls small: oh (poor) and oo (pool) and yew (pewter) and ur (purse) and ar (partner) and ow (power).

## Files

- [pronunciation-chat.md](pronunciation-chat.md) holds a chat in which the author of this repository and an AI chatbot (Claude) look for words near orange with the cards and test the cards against pronunciations from different countries and chase the vowel in book (called the book noise) which no card can spell and count how many English words the cards can spell (about 97 of every 100 words in a 126 thousand word American pronunciation dictionary) and settle on w! as a possible card for the book noise and end with three poems whose rhymes are built from the cards.
- [sound-cards.md](sound-cards.md) lists the 41 cards of the game by family as plain lines for copying plus 5 proposed cards (w! for the book noise in push and oy for the glide in point and au for the vowel in paw and an apostrophe for the catch in uh-oh and x for the scrape in loch) with the reason for each proposed card and a list of common words spelled with w! such as b-w!-k for book.
- [sandbox.html](sandbox.html) is the whole program in one file (the page layout and the sound list and the word list and the game code) so anyone may download the file and open the file in a browser or change the sounds and the words.
- The same program also sits in a separate repository of the author at https://github.com/chmillera-hub/phoneticspellinggame where the program is split into three files named index.html and app.js and styles.css.
