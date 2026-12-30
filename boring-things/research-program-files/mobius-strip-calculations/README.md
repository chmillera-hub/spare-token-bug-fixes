# Calculations behind the Mobius strip document

These twelve small Python programs produced the computer checks mentioned in the document and in the four finding pages beside the document. Each program needs only Python with the numpy package.

- cut_pieces_linking.py builds a band with a chosen number of half twists and slices the band lengthwise into equal strips and counts how many times each pair of resulting loops winds through each other.
- pinch_off_handedness.py checks that a plain loop hiding one right half twist and one left half twist splits crosswise into two Mobius strips of opposite handedness.
- entangled_pair_rules.py simulates two ribbon rules for entangled pairs and compares both rules with the measured quantum behavior.
- half_angle_from_directions.py tests whether the half-angle rule for entangled pairs comes out of evenly random directions in spaces with two to fifty dimensions.
- smallest_paper_strip.py checks that a strip 1.732 times as long as wide folds flat into a triangle Mobius strip with no stretching.
- dimension_followup.py gives exact formulas for the combined test score in two to five dimensions and checks the far-end average in two to six dimensions and compares two mixes of twist arrows that share the same average arrow.
- knots_from_cutting.py names the knot that a center cut leaves behind for bands with one to nine half twists by working out two standard knot numbers.
- spin_rate_for_mass.py works out the loop radius and the laps each second that a ribbon moving at the speed of light would need for the energy of the motion to equal the mass of each particle.
- longer_strip_model.py gives each stretch of strip a fixed energy and compares the lap rates of one big loop and a coiled strip for atoms from hydrogen to uranium.
- twist_joining.py joins left-handed and right-handed Mobius strips end to end and measures the sides and edges and edge winding of the joined band and the energy freed in a simple elastic model.
- gravity_pi_checks.py checks the numbers on the page gravity-pi-reflection.md such as the 2-second pendulum length and gravity at the equator and the poles and the shortfall of circles near the Earth and the Sun and the bending of light and the extra turn of Mercury and the unit-free gravity numbers and the gravity levels added up and the numbers with gravity set to exactly pi squared.
- two_three_strips.py checks the numbers on the page powers-finding.md such as the sixth powers and the loops left after cutting a Mobius strip into equal lengthwise strips and the edge pieces of twisted bands and the loops formed by curves on a donut that wind a power of 2 times one way and a power of 3 times the other.

The folder named shadow-test holds the programs behind the page named shadow-finding.md which counted the different shadows of a Mobius strip and six other shapes and traced the light that passes through the middle of a Mobius strip. The page named README.md inside the shadow-test folder says what each program does.

The program twist_notes_checks.py checks the page named stirring-finding.md such as the edges of twisted bands read as braids and the stirring of curves on a donut shape and one lap of sliding on a Mobius strip and a plain ring and twist_notes_checks_output.txt holds the printed results.

The folder named catalyst-scripts holds the programs behind the page named catalyst-finding.md which fired bendy flat strips at a Mobius strip and at a plain ring and counted the new loops.

The folder named hum-scripts holds the programs behind the page named hum-finding.md which spun strips in smooth water and in sticky fluid and compared a grid of spinning strips with a magnetic field.
