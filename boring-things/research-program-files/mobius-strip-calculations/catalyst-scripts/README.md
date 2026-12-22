# Programs behind the bendy strip catalyst test

These programs check the page named catalyst-finding.md in the mobius-strip-picture-of-physics research folder. The programs need Node and the summary script needs Python.

- skid.js holds the original Mobius strip that gets hit and a plain untwisted ring for comparison and an exact formula for how many times one closed curve winds around another.
- world.js holds the bendy flat strips and the joining rules: a tip that touches its own flat strip pinches off a loop and the leftover piece breaks away and two tips that meet join into one longer strip and finished loops never join anything.
- template.js settles a wide thin strip into the shape a paper Mobius strip takes and saves the shape in template.json.
- geometry.js checks what a strip would become after hugging the Mobius strip for 1 lap or 2 laps and geometry_output.txt holds the printed results.
- mc.js fires random launches and writes one line per launch into the files that start with mc_ (mobius for the Mobius strip and ring for the plain ring and pairs for two strips meeting on the Mobius strip and space for two strips meeting in empty space).
- read3.py summarizes those files and summary_output.txt holds the printed summary.
- pick.js reruns every launch that made a loop with one half twist using steps half as long and half_step_output.txt holds the printed results.
- hunt.js searches for launches that go around the Mobius strip and hunt_5.json holds one search.
- audit.js replays a launch and measures how close the flat strip came to the original and whether a loop goes around the original.
