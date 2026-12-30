# builds the sticky fluid program and runs every test which takes about 45 minutes on 2 processor cores
gcc -O3 -march=native -ffast-math -fopenmp sticky.c -o sticky -lm
mkdir -p out
r(){ n=$1;shift;./sticky "$@" out/$n.bin;echo $n $(date +%T);}
r spin   80 80 80 15 0.02 0.06 4 1 0 0 1 1 0
r roll   80 80 80 15 0.02 0.06 4 1 1 0 1 1 0
r slide  80 80 80 15 0.02 0.06 4 1 2 0 1 1 0
r ring   80 80 80 15 0.02 0.06 4 0 0 0 1 1 0
r two    80 80 80 15 0.02 0.06 4 2 0 0 1 1 0
r three  80 80 80 15 0.02 0.06 4 3 0 0 1 1 0
r half   80 80 80 15 0.02 0.03 4 1 0 0 1 1 0
r thin 80 80 80 15 0.005 0.06 4 1 0 0 1 1 0
r windp 120 72 48 11 0.02 0.05 5 1 0 0.02 1 1 0
r windn 120 72 48 11 0.02 0.05 -5 1 0 0.02 1 1 0
r wind0 120 72 48 11 0.02 0 3 1 0 0.02 1 1 0
r windring 120 72 48 11 0.02 0.05 5 0 0 0.02 1 1 0
r grid4 128 128 40 7 0.06 0.03 5 1 0 0 4 3.3 0
r grid4alt 128 128 40 7 0.06 0.03 5 1 0 0 4 3.3 1
r grid4rand 128 128 40 7 0.06 0.03 5 1 0 0 4 3.3 2
r grid1 128 128 40 7 0.06 0.03 5 1 0 0 1 3.3 0
python3 read_sticky.py > sticky_output.txt
