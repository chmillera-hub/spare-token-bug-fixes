# Songs built from equations

> **About this page:** One AI model (Claude) wrote this page on 7 December 2026 after the author of this repository asked for common chord progressions and beat patterns (including electronic music and drum and bass) to be rebuilt as equations in the prime keyboard program so a listener can see how the equations interact. The author asked for the patterns with only one or two notes to be removed so only complex musical patterns remain. The chord names on this page were checked with the program song_equations.py in the folder boring-things/research-program-files/prime-keyboard-scripts with the printed results beside the program. No other person has reviewed the page.

## The short answer

Most famous chord progressions jump back and forth (C up to G and then back down to A minor) so one straight-line equation cannot spell them. Two equations that loop and take turns can. Each equation counts its own notes with x and the count loops back to 1 after a set number of notes so equation A can play chords 1 and 3 while equation B plays chords 2 and 4 in the gaps. Drum patterns work the same way because each drum is a rule of the form "every N beats starting on beat S".

## How the program counts

- **x counts each equation's own notes:** An equation that plays every 16 beats counts 1 then 2 then 3 on its own slower clock.
- **Loops:** An equation that loops after 2 counts 1 then 2 then 1 then 2 so the equation only ever plays two notes and the two notes alternate.
- **Chords:** A chord equation plays its own note plus the notes two and four white keys above. Skipping every other white key is how ordinary three-note chords are built so the program gets major and minor chords in the right places without being told which is which.
- **The white keys:** The patterns below use the 35 white keys from A0 up to G5 where key 0 is A0 and key 16 is C3.

## Chord progressions as equations

Each pair below plays one chord every 8 beats with equation A on beats 1 and 17 and equation B on beats 9 and 25.

- **Pop four chords:** 5x + 11 (looping 1 to 2) plays C then A minor and −x + 21 (looping 1 to 2) plays G then F so the two equations spell C then G then A minor then F. That loop sits under a huge number of pop songs.
- **Sad pop:** −5x + 26 plays A minor then C and x + 18 plays F then G so the pair spells A minor then F then C then G which is the same four chords starting from the sad one.
- **Fifties doo-wop:** 3x + 13 plays C then F and −x + 22 plays A minor then G so the pair spells C then A minor then F then G.
- **Pachelbel staircase:** −2x + 18 and −2x + 15 each fall two white keys per turn and loop after 4 so the pair spells C then G then A minor then E minor then F then C then D minor then A minor which are the eight chords of Pachelbel's Canon.
- **Spanish descent:** One equation −x + 15 that loops after 4 falls one white key per bar and spells A minor then G then F then E minor. Flamenco players usually use E major for the last chord so the white-key version sounds a little darker.
- **Jazz two five one:** One equation 3x + 14 that loops after 3 climbs three white keys per bar and spells D minor then G then C. A second equation 3x + 20 with the same number in front of x adds the jazzy seventh on top (C then F then B) so the chords turn into D minor seven then G seven then C major seven.
- **House:** 3x + 11 looping after 2 plays A minor then D minor and 3x + 17 adds the sevenths G and C on top.
- **Boom bap:** 2x + 15 looping after 2 plays D minor then F and the plain number 18 (an equation with 0 in front of x) plays E minor every time so the pair spells D minor then E minor then F then E minor.
- **Drum and bass:** 2x + 12 plays A minor then C and x + 11 plays F then G so the pads spell A minor then F then C then G.

A bass line in each song is the same equation minus 7 because 7 white keys make one octave. So the bass equation 5x + 4 under the chord equation 5x + 11 always plays the root of the chord one octave down.

## Drum patterns as equations

The rock and house and boom bap patterns count 8 beats per bar and the drum and bass and trap patterns count 16 steps per bar.

- **Rock beat:** Kick every 4 beats from beat 1 and snare every 4 beats from beat 3 and hi-hat every beat.
- **Four on the floor (house):** Kick every 2 beats from beat 1 and clap every 4 beats from beat 3 and hi-hat every 2 beats from beat 2 so the hi-hat lands between the kicks.
- **Drum and bass two-step:** Kick every 16 steps from step 1 and a second kick every 16 steps from step 11 and snare every 8 steps from step 5 and hi-hat every 2 steps.
- **Trap half time:** Hi-hat every step and kicks every 16 steps from steps 1 and 11 and one snare every 16 steps from step 9 so the snare lands half as often as in rock.
- **Boom bap:** Kick every 8 beats from beat 1 and a second kick every 8 beats from beat 6 and snare every 4 beats from beat 3 and hi-hat every beat.

A rhythm that does not repeat at one even spacing needs two equations. The drum and bass and boom bap kicks each use two kick equations for that reason.

## The prime riff

A prime-beat equation plays only when the beat's place inside each 32 beats is a prime number. The beats 2 and 3 and 5 and 7 and 11 and 13 and 17 and 19 and 23 and 29 and 31 fire inside each 32 beats so the gaps between the primes (1 then 2 then 2 then 4 then 2 then 4 then 2 then 4 then 6 then 2) turn into a rhythm of short and long notes that repeats like a riff.

- **Over sad pop:** The riff x ÷ 2 + 18 plays F3 then F3 then G3 then A3 then C4 then D4 then F4 then G4 then B4 then E5 then F5 so the riff climbs through two octaves in each 32 beats.
- **In the trap pattern:** The riff x ÷ 2 + 14 plays B2 then B2 then C3 then D3 then F3 then G3 then B3 then C4 then E4 then A4 then B4.

## Watching the equations interact

The program [keyboard.html](keyboard.html) shows a beat grid with one row per checked equation and one column per beat. A colored box marks each beat where that equation plays and the number inside the box is the x the equation used so a viewer can watch the two chord equations trade turns while the drum equations interlock. The program also shows each note beside the equation that played the note with the equation's answer and the key the answer landed on.
