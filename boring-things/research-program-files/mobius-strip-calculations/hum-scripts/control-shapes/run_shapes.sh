# needs hum.py and read_sticky.py from the folder above copied beside these programs and takes about an hour on 2 processor cores
gcc -O3 -march=native -ffast-math -fopenmp sticky_shapes.c -o sticky_shapes -lm
python3 shapes_to_points.py
mkdir -p out
r(){ n=$1;shift;./sticky_shapes "$@" out/$n.bin;echo $n $(date +%T);}
r c_shake 80 80 80 15 0.02 0.06 4 pts/shaker.bin 3 0 1 1 0
r c_swing 80 80 80 15 0.02 0.06 4 pts/shaker.bin 4 0 1 1 0
for i in ball lump1 lump3 offball tipup cut mobius wavy3 uneven;do r c_$i 80 80 80 15 0.02 0.06 4 pts/$i.bin 0 0 1 1 0;done
r c_gridball 128 128 40 7 0.06 0.03 5 pts/smallball.bin 0 0 4 3.3 0
r c_gridtiny 128 128 40 7 0.06 0.03 5 pts/tinyball.bin 0 0 4 3.3 0
r c_oneball 128 128 40 7 0.06 0.03 5 pts/smallball.bin 0 0 1 3.3 0
python3 read_shapes.py > control_sticky_output.txt
