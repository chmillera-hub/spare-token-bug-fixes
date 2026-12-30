# Programs behind the control test for the Mobius strip ripple

These programs produced the numbers on the page named ripple-control-finding.md in the folder mobius-strip-picture-of-physics. The programs use hum.py and read_sticky.py from the folder above so copies of those two files belong beside these programs before running.

- control.py spins 26 shapes in smooth slippery water and compares each ripple with the ripple of a Mobius strip and also works out four kinds of vibrating balls. The results are in control_output.txt.
- copy_with_two_motions.py checks how much of the Mobius ripple a circling ball and a leaning ring can copy. The results are in copy_with_two_motions_output.txt.
- shapes_to_points.py turns each shape into marker points and sticky_shapes.c spins or shakes the points in a box of thick fluid.
- run_shapes.sh runs every sticky fluid test and read_shapes.py compares the runs. The results are in control_sticky_output.txt.
