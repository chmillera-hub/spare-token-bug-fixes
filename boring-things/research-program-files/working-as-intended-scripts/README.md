# Programs behind the game Working as Intended

- engine.js holds every rule with no drawing in it.
- content1.js to content4.js hold every word that anybody says.
- art.js draws the street and the faces and sound.js makes the sounds and ui.js runs the screen.
- text-player.js runs the version that is played by typing.
- build.py joins the pieces into play.html (the phone version) and play-in-text.js (the typed version). Run it with python3 build.py.
- players.js runs fifteen test players with one habit each and three thousand who press things at random. Run it with node players.js.
- explore.js runs four thousand test players who mix habits. shape.js prints the connection bar for each of the twenty-eight nights. checktext.js looks for missing lines in thousands of lives.

The plan and the finished game sit in the research folder under ai-research-library/opus-5.6/game-design.
