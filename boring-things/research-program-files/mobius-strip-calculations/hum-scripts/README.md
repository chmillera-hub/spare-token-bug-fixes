# Programs behind the spinning strip hum

These programs produced the numbers on the page named hum-finding.md in the folder mobius-strip-picture-of-physics.

- hum.py treats the water as perfectly slippery and finds the pulses per turn for 0 to 6 half twists and the match between spinning and rolling inside out and the push along the spin line and the loudness at several speeds in air and water. The results are in hum_output.txt.
- grid.py checks the slippery water program against a flat disc with a known answer and adds up the ripples of 1 to 256 strips and works out the magnetic field of the same grids and measures the pull between two humming strips. The results are in grid_output.txt.
- sticky.c simulates a box of thick fluid with strips that drag the fluid.
- run_sticky.sh runs every sticky fluid test and read_sticky.py compares the runs with each other and with the magnetic field of the same grid. The results are in sticky_output.txt.
- grid_picture.py draws the picture hum-grid.png.

The Python programs need the numpy package and grid_picture.py also needs the pillow and opencv-python packages. The file sticky.c needs a C compiler such as gcc.

The folder named control-shapes holds the programs behind the page named ripple-control-finding.md which ran the same tests on plain loops and wavy loops and balls.
