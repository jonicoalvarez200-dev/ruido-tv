date +%s; for b in ruido bomberos; do for i in 0 1 2 3; do node render.js $b r $i 4 & done; wait; echo $b $(date +%s); done; echo FIN
