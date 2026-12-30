# Crownmarch game

> **About this page:** The author of this repository designed the rules of Crownmarch one request at a time in a chat and an AI chatbot (Claude) wrote the whole game from those requests which means no person has read the code line by line.

Crownmarch is a free castle strategy game for phones that runs in a web browser where one person plays against three computer players on a single island with a glowing circle in the middle.

## Play the game

Tap this address on a phone or a computer to play because the game needs no download and no account: https://chmillera-hub.github.io/spare-token-bug-fixes/1-research-click-here-first/crownmarch-game/play.html

The game needs an internet connection on the first load because the page fetches the free 3D drawing library named three.js from a public library server and the game stays blank with a red notice if that library cannot load.

## How the game works

- Four kingdoms sit in the four corners of the island (Redhold and Thornwood and Sunspire and Moonveil) and each kingdom has its own color and its own bonus and its own hero so the kingdom screen shows exactly what each kingdom gives before the player picks one.
- The player builds an army by picking one unit out of three offered units three times in a row and the game fills the rest of the army with random units so every match starts a little different from the last match.
- Every kingdom gets the same number of coins every second so no player can pull ahead by being rich and the coins buy new units and upgrades.
- Each unit type comes out of the castle on its own timer (for example one mouse every few seconds or a handful of footmen at a slower pace) and the hero of the kingdom comes out about every 30 seconds with special abilities such as a healing light or a storm of magic or a cry that makes nearby units stronger.
- An upgrade raises the level of a unit type and every unit of that type already on the island gets the new strength right away with a notice on the screen so the player sees the upgrade land.
- New units walk to the middle of the center circle by default and the player can tap a unit card and then tap a spot on the map to send that unit type somewhere else such as the home castle or a rival castle.
- A tap on the map with no card picked moves the whole main army to the tapped spot while units already in a fight finish the fight first and units that get hit turn and answer the unit that hit them.
- A unit that steps inside the center circle stays there and fights on its own and no longer follows taps so sending units into the circle is a real choice with a real cost.
- Any kingdom with at least one unit inside the circle earns the same amount of castle experience every second and the experience raises the castle from level 1 to level 3 which means more room for units and a castle with more health and stronger bolts.
- Each castle fires bolts at enemy units that come close so a player who is being chased by a rival can pull units back home and get help from the castle.
- Fatigue begins when any castle reaches level 3 or when 5 minutes have passed and fatigue takes a little more health from every castle each second until only one castle stands.
- The barrier around the center circle collapses the moment fatigue begins so every unit that was stuck inside the circle follows taps again and one tap can move every unit on the player's side at once.
- Small numbers float above units when units take damage or get healed so the player can see which unit is hurting which unit and which healer is helping.
- The opening view shows all four castles on one phone screen and two fingers can pinch to zoom in or out.

## What was tested and what was not

The chatbot ran full matches with only computer players many times and the matches lasted between about 5 and a half minutes and 7 minutes with fatigue starting after about 4 minutes and different kingdoms won different matches. The chatbot also checked in a phone-sized browser window that units leave the circle and follow a tap after the barrier collapses and that every hero ability fires and that an upgrade raises the health of units already on the island and that the buttons stay on the screen on a short phone screen. The chatbot could not hear the music or the sound effects and could not hold a real phone so the sound balance and the frame rate on a real phone are untested.

## Files

- [play.html](play.html) is the whole game in one file (the rules and the computer players and the 3D drawing code and the music code) so anyone may download the file and open the file in a browser or change the rules.
