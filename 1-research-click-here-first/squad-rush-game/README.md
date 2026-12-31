# Squad Rush game

Squad Rush is a free phone game that runs in a web browser and an AI chatbot (Claude Fable 5.2) wrote the whole game from prompts in a chat.

## Play the game

Tap this address on a phone or a computer to play because the game needs no download and no account: https://chmillera-hub.github.io/spare-token-bug-fixes/1-research-click-here-first/squad-rush-game/play.html

A second copy of the game lives on claude.ai at this address: https://claude.ai/artifact/TTDq6L9H1QE9Wsm1AsecaW

Both addresses run the same version of the game because the author shared the claude.ai copy with the public.

## How the game works

A squad of blue soldiers runs up a road and shoots without any button while a thumb drags the squad left and right. The game copies the style of the lane shooter commercials that show up between mobile games.

- Blue number gates add soldiers and red enemies remove a soldier with each touch.
- Small groups of basic mobs now fill the quiet stretches of road in all twenty stages so the squad's bullets keep hitting something. Each basic mob gets tougher as the squad gets stronger so late groups do not melt on sight.
- Each row of bonus gates gives the squad one pick so the player chooses between more soldiers or a multiplier or faster firing or more damage or blast rounds or an ally.
- Enemies never walk on a conveyor belt so a squad that camps on the belt shoots at nothing and gets swarmed from the side.
- Yellow cages hold special units: a Laser Gunner and a Flamethrower and a Blade Thrower whose blade bounces off the road walls and a Rocketeer and a Frost Mage who slows enemies.
- Stages 1 to 10 each add one trick such as barrels with prizes and gates that rise when shot and saws and giants and a boss with 50000 HP.
- Stages 11 to 20 each have a landscape and a trick such as domino lines that fall flat into bonus tiles and yellow pillars that crush the enemies under the falling pillar and golems that split into smaller golems and portals that keep sending out enemies and a red fortress that sends out crowds and a Bone King boss with about 50000 HP.
- A yellow cage in some of the later stages holds a Tesla Coil whose lightning jumps from enemy to enemy.
- The INVULNERABLE bonus sits before some of the biggest fights and keeps every soldier in the squad safe for 7 seconds.
- Every stage from 1 to 10 has turrets of three kinds: an orange turret fires straight down the road and a purple turret marked x3 fires a fan of three shells and a red turret marked AIM fires at the spot where the squad stood at the moment of firing.
- Most bonus rows and several prize barrels slide side to side so the player steers the squad to line up with the wanted bonus and a player who looks away can miss a bonus.
- Spikes sit on some conveyor belts and beside some bonus rows so the squad hops off a belt and back on.
- Each stage opens on a start card with the instructions and the stage stays frozen until the player taps Start.

## What was tested and what was not

The stages are set so that a decent player should win about half of the time because a stage that can be lost gives a reason to try again. A scripted player that looks about two seconds ahead ran every stage at least 36 times. That player won between about 4 in 10 and 7 in 10 runs on most stages. The first two stages are easier because the player is learning the controls and the scripted player won between 7 in 10 and 8 in 10 runs there.

The same scripted player measured quiet time which means any stretch longer than about half a second where no bullet hits anything. Quiet time used to fill as much as 45 percent of a stage and one stage had more than 11 seconds of quiet in a row. Quiet time now stays near 1 percent in most stages and about 5 percent in the first stage. The longest quiet stretch in a typical run is about one second.

All twenty stages also ran in a phone-sized browser window with no script errors. The chatbot could not hear the music or the sound effects and could not hold a real phone so the sound balance and the frame rate on a real phone are untested. No person has checked the new difficulty.

## Files

- [play.html](play.html) is the whole game in one file (drawing code and music code and all twenty stages) so anyone may download the file and open the file in a browser or change the stages.
