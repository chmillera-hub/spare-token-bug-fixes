# Do cutting patterns show up in physical reality?

> **About this page:** One AI model (Claude Opus 5.6) wrote this page on 22 December 2026 after the author of this repository asked whether the counts of cut shapes help anyone understand the deeper structure of math or physics or whether the counts are a neat fact that a person forgets. The test numbers come from average_sides.py in the folder boring-things/research-program-files/cutting-gluing-scripts. The claims about rocks and AI programs and particle physics come from the linked papers. No other person has reviewed the page.

## The short answer

The exact counts such as 2 then 8 then 36 then 144 look like a neat fact because a search turned up no use for them. The simple rule that produces the counts is a different story because the same rule predicts the average shape of broken rock.

## The rule underneath the counts

Every straight cut adds one piece and four sides. Every crossing of two cuts also adds one piece and four sides. So each step brings in new pieces at a rate of exactly four sides per piece and the average gets pulled toward 4 no matter where the cuts land.

- **A square** starts at 4 so the average piece has exactly 4 sides after one cut or thirty cuts. Single pieces can have 3 or 7 sides and the average never moves as long as no cut hits a corner.
- **A triangle** starts at 3 so the average begins low and climbs. Random cuts gave 3.50 after one cut and 3.85 after four cuts and 3.99 after thirty cuts.

The square is therefore the balance point of straight cutting on a flat sheet. Nobody aims for 4 because each cut is random and the number 4 shows up anyway.

## The same rule in solid blocks points to the cube

Flat planes slicing through a solid block have a balance point too. The program cut a cube with random flat planes and counted the faces on every piece.

- 1 plane left an average of 6.000 faces per piece.
- 4 planes left an average of 6.005 faces per piece.
- 20 planes left about 260 pieces with an average of 6.001 faces per piece.

A cube has 6 faces. So random slicing makes pieces of every odd shape and the average piece keeps the face count of a cube.

## Rocks follow the rule

A team of researchers compared this geometry with real broken rock in [a paper from 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7414180) and reported that natural rock fragments average out to the face and corner counts of a cube. The same paper looked at flat cracking such as dried mud and the plates of the Earth's crust. Flat crack patterns gather around two kinds of average piece which are four sided pieces and six sided pieces.

The four sided kind matches the cutting rule on this page because one crack runs straight through or stops at an older crack. The six sided kind appears when cracks meet three at a time like the letter Y. So a person can look at a dried mud flat and read how the cracks formed by counting sides.

## AI programs slice space the same way

Many AI programs are built from small switches called neurons. In a common design [each neuron in the first layer makes one straight cut](https://arxiv.org/pdf/1901.09021) through the space of possible inputs. The program then follows one simple straight-line rule inside each piece. The number of pieces is used as a measure of how complicated a pattern the program can learn.

The rule from the page [cut-findings.md](cut-findings.md) counts those pieces when there are two inputs and one layer: 1 + cuts + crossings. Three neurons give at most 7 pieces and four neurons give at most 11 pieces which are the same limits as in the pictures of cut triangles.

## Particle physics adds up pieces of a shape

Physicists who study colliding particles found that for some simplified theories the chance of an outcome can be computed from a many-sided shape. [The shape can be divided into pieces and the answers of the pieces add up to the full answer](https://arxiv.org/pdf/1912.09163) no matter how the shape is divided. That idea is about cutting and gluing and does not use the counts 2 and 8 and 36 and 144.

## Codes and layouts work like temperature and atoms

Physics describes a cup of coffee with one temperature even though the atoms can be arranged in a gigantic number of ways that all give the same temperature. The side codes do the same thing on a tiny scale because one code such as 333444 covers 12 different layouts of three cuts on a triangle.

Random cuts do not treat all codes equally. With three random cuts through a triangle the two codes 3345 and 33445 took about 51% of all results while a code such as 3333 never appeared because 3333 needs cuts that hit corners or meet exactly on the edge. Heat works by the same kind of counting since the outcome with the most arrangements is the outcome people see.

Careless cuts also reach only a small part of the full list. Three random cuts reached 13 of the 36 triangle codes and four random cuts reached 44 of the 144 codes in 40000 tries each. The other codes need aimed cuts that pass through a corner or meet on the edge or share one point so those codes are the ones a person has to make on purpose.

## What the evidence does not support

- The triangle counts 2 and 8 and 36 and 144 are close to multiplying by 4 each time but the steps are 4 then 4.5 then 4. So the counts are not a clean law.
- Nothing here shows that space itself is made of cuts. The rock result describes how things break.
- The number 4 in the count growth and the 4 sides per piece may be a coincidence because no proof on this page connects them.
