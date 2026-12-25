# the ink: a fluid solve, about 4 minutes on 4 cores and 1.5 GB in fr/
mkdir -p fr; gcc -O3 -march=native -ffast-math -fopenmp sim.c -o sim -lm; ./sim 14 165 1 2>/dev/null
