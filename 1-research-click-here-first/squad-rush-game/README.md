# Squad Rush game

Squad Rush is a free phone game that runs in a web browser and an AI chatbot (Claude Fable 5.2) wrote the whole game from prompts in a chat.

## Play the game

Tap this address on a phone or a computer to play because the game needs no download and no account: https://chmillera-hub.github.io/spare-token-bug-fixes/1-research-click-here-first/squad-rush-game/play.html

A second copy of the game lives on claude.ai at this address: https://claude.ai/artifact/TTDq6L9H1QE9Wsm1AsecaW

Both addresses run the same version of the game because the author shared the claude.ai copy with the public.

## How the game works

A squad of blue soldiers runs up a road and shoots without any button while a thumb drags the squad left and right. The game copies the style of the lane shooter commercials that show up between mobile games.

- Blue number gates add soldiers and red enemies remove a soldier with each touch.
- Large groups of weak basic mobs fill the road in all twenty stages so the squad's bullets keep hitting something. Basic mobs get tougher farther up the road.
- Each row of bonus gates gives the squad one pick and any good pick is worth about the same because every weapon upgrade also brings extra soldiers.
- Eight special upgrades sit among the gates and barrels. PIERCE sends bullets through enemies and SPREAD fires extra bullets to both sides and CRIT makes some shots hit six times harder and MEDIC keeps adding soldiers and BOUNTY recruits soldiers for kills and SHIELD blocks hits and TAR slows enemies and MAGNET grabs bonuses from farther away and doubles the drops.
- Four pairs of upgrades make a secret combo with an extra power. The start card says when a stage holds a pair but does not say which pair.
- Enemy strength is fixed for each stage and each place on the road. A missed upgrade never changes an enemy so the whole cost of a missed upgrade is a weaker squad. A counter at the top of the screen shows how many upgrades the squad has collected.
- Turrets and giants and champions and portals and big golems drop a small random bonus such as soldiers or faster fire or a freeze or an air strike. The squad collects the bonus by running over the bonus. Bosses and the fortress drop nothing.
- Enemies never walk on a conveyor belt so a squad that camps on the belt shoots at nothing and gets swarmed from the side.
- Yellow cages hold special units: a Laser Gunner and a Flamethrower and a Blade Thrower whose blade bounces off the road walls and a Rocketeer and a Frost Mage who slows enemies.
- Stages 1 to 10 each add one trick such as barrels with prizes and gates that rise when shot and saws and giants and a boss with about 156000 HP.
- Stages 11 to 20 each have a landscape and a trick such as domino lines that fall flat into bonus tiles and yellow pillars that crush the enemies under the falling pillar and golems that split into smaller golems and portals that keep sending out enemies and a red fortress that sends out crowds and a Bone King boss with about 251000 HP.
- A yellow cage in some of the later stages holds a Tesla Coil whose lightning jumps from enemy to enemy.
- The INVULNERABLE bonus sits before some of the biggest fights and keeps every soldier in the squad safe for 7 seconds.
- Every stage from 1 to 10 has turrets of three kinds: an orange turret fires straight down the road and a purple turret marked x3 fires a fan of three shells and a red turret marked AIM fires at the spot where the squad stood at the moment of firing.
- Most bonus rows and several prize barrels slide side to side so the player steers the squad to line up with the wanted bonus and a player who looks away can miss a bonus.
- Spikes sit on some conveyor belts and beside some bonus rows so the squad hops off a belt and back on.
- Each stage opens on a start card with the instructions and the stage stays frozen until the player taps Start.

## What was tested and what was not

Every stage starts gentle so the squad can collect the first two upgrades and break the first barrels and cages. The road then gets tougher up to the last upgrade and the final stretch is the toughest part so the player gets to show off the upgrades. Early stages end as tough as late stages. A careful scripted player that looks about two seconds ahead ran every stage 16 times in each of these three ways:

- The scripted player picked any good upgrade at random and won about 53 percent of the runs.
- One upgrade spot was taken away and the scripted player won about 21 percent of the runs. Stage 19 was the most forgiving at 56 percent.
- Two upgrade spots were taken away and the scripted player won about 4 percent of the runs.

None of the lost runs with every upgrade spot in place ended before the second upgrade and about 9 in 10 of those lost runs ended in the last third of the stage.

A person can plan farther ahead than the scripted player so a person may win more often than these numbers say.

The same scripted player measured quiet time which means any stretch longer than about half a second where no bullet hits anything. Quiet time used to fill as much as 45 percent of a stage. Quiet time now stays at about 2 percent or less in every stage.

All twenty stages also ran in a phone-sized browser window with no script errors. The chatbot could not hear the music or the sound effects and could not hold a real phone so the sound balance and the frame rate on a real phone are untested. No person has checked the new difficulty.

## Files

- [play.html](play.html) is the whole game in one file (drawing code and music code and all twenty stages) so anyone may download the file and open the file in a browser or change the stages.
