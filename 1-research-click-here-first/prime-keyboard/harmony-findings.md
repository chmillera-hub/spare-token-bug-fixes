# Primes on a circle of 60 piano keys

> **About this page:** One AI model (Claude) wrote this page on 7 December 2026 after the author of this repository asked for the earlier circle experiments to be redone with musical notes in place of 360 units. The author picked five octaves of piano keys (60 keys) so low and high notes both appear while the music wraps back to the start and asked for the lowest key to sit at the start of the circle. The author then asked for several equations to play at the same time and for offsets that make the primes sound more melodic or harmonic. The counts on this page were made with the programs in the folder boring-things/research-program-files/prime-keyboard-scripts with the printed results beside the programs. No other person has reviewed the page.

## The short answer

- **Where each number lands:** Five octaves of a piano hold 60 keys because each octave holds 12 keys (7 white and 5 black). Each whole number lands on the key at its remainder after dividing by 60 so key 0 is A0 (the lowest key of a full piano) and key 59 is G#5 and the number 61 wraps back down to key 1.
- **The primes play one chord forever:** After 2 and 3 and 5 every prime lands on one of only 16 keys and every one of those keys is an A# or a D or an E or a G#. The 17984 primes below 200000 spread almost evenly over those 16 keys with between 1104 and 1141 primes on each key.
- **Halving makes melodies:** Dividing each prime by 2 (rounded down) before placing the prime on the circle turns big jumps into small steps and lands the primes on a small set of notes that sound good together.
- **Equations that never clash:** Two equations of the form a × x + b always sound sweet together when the numbers in front of x differ by 4 or 8 or 12 and the added numbers differ by a multiple of 4.

## Why the primes only play A# and D and E and G#

A key's place inside its octave is the number's remainder after dividing by 12 because each octave holds 12 keys. A prime above 3 cannot be divided evenly by 2 or 3 so the remainder after dividing by 12 has to be 1 or 5 or 7 or 11. Counting up from A those four steps land on A# and D and E and G#.

The fives knock out a few more keys. The keys numbered 25 and 35 and 55 carry the right note names (A#2 and G#3 and E5) but only numbers that end in 5 or 0 land there after removing whole laps of 60. No prime past 5 ends in 5 or 0 so those three keys stay silent and the prime 5 itself plays D1 only once.

The four notes form two pairs that each sit exactly half an octave apart (A# with E and D with G#). Half an octave is the most unsettled gap in music. Musicians call those four notes together a French sixth chord which classical composers used to build tension right before a big resolution so the primes hold that tense chord without ever resolving.

## Halving the primes

Whole primes jump far between notes because a gap of 6 between two primes turns into a jump of 6 keys. The program measured how often the melody moves 5 keys or fewer from one prime to the next across 300 primes starting at 7.

- **All 60 keys:** 38% of moves are small with whole primes and 83% with halved primes.
- **The 35 white keys:** 19% of moves are small with whole primes and 59% with halved primes.
- **The five-note scale (A and C and D and E and G repeated over 25 keys):** 19% of moves are small with whole primes and 37% with halved primes.

Halving also changes which notes appear.

- **The eight-note scale:** Halved primes on all 60 keys only land on A and B and C and D and D# and F and F# and G#. Every prime above 3 leaves a remainder of 1 or 5 or 7 or 11 or 13 or 17 or 19 or 23 after dividing by 24 so half of each prime leaves only eight remainders after dividing by 12. Those eight notes alternate whole steps and half steps which gives a spooky scale that film scores often use for suspense.
- **The A minor seven chord:** Halved primes on the five-note scale only land on A and C and E and G which are the four notes of an A minor seven chord. Every prime above 5 ends in 1 or 3 or 7 or 9 so half of each prime ends in 0 or 1 or 3 or 4 and never leaves a remainder of 2 after dividing by 5. The D slot of the scale therefore stays empty and any stack of voices on that scale stays sweet.
- **No home note on the white keys:** Whole primes on the 35 white keys never land on A after the prime 7. The 35 white keys hold five copies of 7 letters and a prime above 7 never divides evenly by 7 so the A slot (remainder 0) stays empty.

## Sweet gaps and grinding gaps

The program scored each setting by counting every pair of notes that sound on the same beat. A pair counts as sweet when the gap between the two keys after removing whole octaves is 0 or 3 or 4 or 5 or 7 or 8 or 9 keys because those gaps sit inside ordinary major and minor chords. A pair counts as grinding when the gap is 1 or 2 or 6 or 10 or 11 keys because those gaps rub against each other. The score measures how often notes clash and not whether a pattern moves a listener.

- **Same number in front of x:** Two equations with the same number in front of x keep the same gap forever so the pair slides around the circle like one chord shape.
- **Numbers in front of x that differ by 4 or 8 or 12:** The gap between the two equations only cycles through 0 then 4 then 8 keys. Every one of those gaps sounds sweet as long as the added numbers differ by a multiple of 4. A search of every partner for the equation x on all 60 keys found that 9x + 0 and 9x + 4 and 9x + 8 and 9x + 12 and 9x − 4 and 9x − 8 and 9x − 12 and 5x + 12 all scored 100% sweet.
- **Numbers in front of x that differ by 6:** The gap flips between 6 keys and 0 keys which grinds half the time. Adding 3 or 9 to one equation shifts the gap to flip between 3 and 9 keys so x and 7x + 3 and x and 7x + 9 both scored 100% sweet. The trio x + 24 and 7x + 27 and 13x + 24 also scored 100% because 13x always lands on the same note name as x.
- **The three equations the author proposed:** 2x and 4x − 2 and x − 10 scored 53% sweet on all 60 keys. The pair 2x and 4x − 2 stays 2x − 2 keys apart which steps through every even gap including the grinding 2 and 6 and 10 so that pair scored 50%. Both of those equations only land on even keys so the pair plays a scale made only of two-key steps which sounds floating and dreamlike. The same three equations scored 67% on the white keys and 80% on the five-note scale.

## Settings for primes with offsets

Each setting below plays one prime each second and every equation uses that prime as x. The divide sign means divide and round down so x ÷ 2 turns the prime 13 into 6.

1. **Minor chords on halved primes:** x ÷ 2 + 24 and x ÷ 2 + 27 and x ÷ 2 + 31 on all 60 keys build a minor chord on each note of the eight-note scale and scored 100% sweet with 81% small moves.
2. **Bright prime chords:** x + 24 and x + 28 and x + 31 on all 60 keys build a major chord on each whole prime and scored 100% sweet because the three equations share the same number in front of x.
3. **Open chords on halved primes:** x ÷ 2 + 14 and x ÷ 2 + 16 and x ÷ 2 + 21 and x ÷ 2 + 23 on the white keys stack a low note and a third and both of those again one octave up and scored 100% sweet.
4. **Five-note bells:** x ÷ 2 + 5 and x ÷ 2 + 10 and x ÷ 2 + 12 and x ÷ 2 + 15 on the five-note scale scored 100% sweet because every voice stays on A and C and E and G.
5. **Echo canon:** x ÷ 2 + 10 plays together with the prime before ÷ 2 + 10 and two primes back ÷ 2 + 10 on the five-note scale so each prime's note keeps sounding under the next two primes like a round. The canon scored 88% sweet on the five-note scale and only 65% on the white keys and 58% on all 60 keys.

A full three-note chord on the white keys (x ÷ 2 + 14 and x ÷ 2 + 16 and x ÷ 2 + 18) scored 94% because the chord built on B uses B and F which sit 6 keys apart and grind.

## Scores for the chord patterns in the program

- **Falling fifths:** Major chords that fall 7 keys per chord (−7x − 12 and −7x and −7x + 4 and −7x + 7) scored 100% sweet.
- **Rising chords:** x − 7 and x and x + 2 and x + 4 on the white keys scored 95% sweet.
- **Circle of chords:** 3x + 7 and 3x + 14 and 3x + 16 and 3x + 18 on the white keys scored 95% sweet and dropped to 83% once a climbing melody (x + 21) joined because the melody rubs against some chords.
- **Five-note rain:** Four equations at different speeds on the five-note scale scored 67% by the strict count. The five-note scale has no half steps so the grinding pairs there are whole steps which sound much softer than the half steps on all 60 keys.

## What the tests show and leave open

The counts show which notes each rule can reach and how often notes clash. The counts cannot say which pattern a listener will love because rhythm and register and the sound of each note matter too. The program [keyboard.html](keyboard.html) lets a listener hear every setting on this page and build new ones.
