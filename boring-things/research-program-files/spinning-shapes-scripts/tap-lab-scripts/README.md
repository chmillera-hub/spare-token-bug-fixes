# Programs behind the spin and tap lab

These programs check the page named tap-findings.md in the spinning-shapes research folder. The programs need Node and the checking program verify.py also needs Python with numpy and scipy.

- phys.js holds the physics that the web page tap-lab.html also uses which covers the stiff shapes and the bead and spring noodle.
- traces.js runs every experiment for 40 turns and prints the smallest and largest lean and the number of flips and traces_output.txt holds the printed results together with the results of verify.py.
- verify.py compares the T shape with a separate high precision solver and with the textbook flip time.
- softness_checks.js launches the noodle with one half twist six ways at each softness and softness_checks_output.txt holds the printed results.
- twist_checks.js launches noodles with zero to three half twists six ways at each softness and twist_checks_output.txt holds the printed results.
- same_shape_check.py shows that a spinning Mobius strip and a Mobius strip turning inside out at half speed fill the same places and same_shape_check_output.txt holds the printed results. The matching web page is named inside-out-mobius.html.
- hidden_spin_lab.py points six instruments at a spinning strip and a rolling strip and a frozen looking strip and hidden_spin_lab_output.txt holds the printed results. The matching page is named hidden-spin-finding.md in the mobius-strip-picture-of-physics research folder.
