# Cube sums

This folder holds questions and answers about adding whole cubes together and what is left over when the pieces are rebuilt into a bigger cube or into a box and about layers of cubes built around one cube. The author of this repository asked the questions and an AI model (Claude) wrote the programs and the pages on 30 November 2026 and 5 December 2026 and no other person has rechecked the pages.

- [cube-findings.md](cube-findings.md) shows that the first cubes always add up to a flat square and lists runs of cubes that make an exact cube (such as sides 3 to 5 making side 6) and explains why two cubes never make a cube while two recipes miss by exactly one piece forever and which leftover sizes can never happen (4 and 5 and every gap that leaves 4 or 5 after dividing by 9) and ranks the boxes closest to a cube with a deeper search up to side 5000 (the closest pair with no common factor is 3397 and 3923 which make 4634 by 4635 by 4636).
- [layers-findings.md](layers-findings.md) counts the layers built around one square or one cube under four touching rules (8 then 16 then 24 for flat rings and 26 then 98 then 218 for solid shells and 6 then 18 then 38 for solid layers that only touch face to face) and shows that the running totals of the full rules are the odd numbers squared and cubed.

The programs sit in the folder boring-things/research-program-files/cube-sums-scripts.
