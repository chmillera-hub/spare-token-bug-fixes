# Raising the next generation

[Read the Deep Dive](../who-was-the-extra-time-for.md) · [Original 19-rule experiment](../../../opus-5.6/experiments/nineteen-rules/README.md) · [The Emotional Framework](../../../../emotional-framework/emotional-framework.md)

This is a simulation of invented creatures. Every cost, preference, success probability and inheritance rule below is a design choice. There are no human observations or estimates of human fertility here.

## What to open

[Adult and family outcomes](rates.csv) gives rates. [Event counts](totals.csv) gives their denominators. [Four reproductive rounds](generations.csv) counts each young creature once. [Paired differences](contrasts.csv) includes uncertainty across worlds. [Original rerun](original.txt) contains the unchanged Opus run. The [second seed](repeat/) has the same four summary files from 4,000 new worlds.

The primary run uses seed 2026. The repeat uses 2027 with exactly the same extension. The 2026 rerun of the original is separate from both extended runs.

## Run from this directory in a checkout

Python 3.12, NumPy 2.3.5, pandas 2.2.3 and GCC 14.2 on x86-64 were used. No source is downloaded at runtime. Run in a clean working directory if you want to preserve the committed summaries. The last command writes the four summary CSV files in the current script directory.

```sh
python3 build.py
python3 run.py 4000 6 2026
python3 analyse.py
```

The middle argument sets worker count. Blocks use independent world indices so one worker gives the same data. Replace 2026 by 2027 to regenerate the second run. A short smoke test can use 20 worlds. [build.py](build.py) reads the [original engine](../../../opus-5.6/experiments/nineteen-rules/creatures.c), checks its SHA-256 and inserts adult hooks in a disposable life.generated.c. It accepts an optional explicit path to this [pinned copy](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/272ad9becd10df922e781cd758c1499319972246/1-research-click-here-first/ai-research-library/opus-5.6/experiments/nineteen-rules/creatures.c). [care.h](care.h) runs encounters. [care.c](care.c) runs the groups, pairing, care and inheritance. [run.py](run.py) produces worlds.csv locally. [analyse.py](analyse.py) validates it and computes the published counts. The large per-world intermediate is regenerated rather than committed. Floating-point differences across compilers can change paths through the simulation.

To rerun the unmodified control independently, from this directory use

```sh
gcc -O3 -march=native ../../../opus-5.6/experiments/nineteen-rules/creatures.c -lm -o creatures
./creatures 4000 2026 1 0 > original.txt
```

## What changes in the extension

The original adult model has 10 focal creatures per initial group, a hidden landscape, seasons, injuries, learning, storage, fatigue, visits, gifts and up to four extra agents who ask for food. I kept the family chooser, the original giving rule associated with Guilt, and the default without a bonus for having neighbors. The extra agents never breed or enter the new encounters. Adult life lasts up to 1,000 turns. As in the original, death on turn zero contributes zero turns. The adult hunger and health rates count processed actions, including terminal actions. Deaths from encounters are checked before those actions.

The main comparison has four policies. Ordinary has neither new behavior. Study has targeted Boredom. Peace has the extra Guilt behavior. Both has both. Ordinary retains the original food sharing. A fifth policy, wander, retains the old Boredom exploration instead. The new study policy replaces that wandering. All other agents can still explore via the original Impulsivity rule.

Uniform groups start with ten agents using the same policy. Mixed groups start with two or three of each of the four main policies, shuffled with rotating counts. Each policy gets 10,000 founder slots across 4,000 worlds. Compare policies in mixed groups to study personal outcomes within a shared environment. Compare uniform groups to study effects when everybody adopts a behavior. The baseline and extension have different conflict rules. Compare lifespan within the appropriate run.

### Practice

After three familiar gathering outcomes in a row (prediction error under 0.4 times the world's richness, with intervening non-gathering turns allowed), a learner practices its next missing skill when energy is at least 10, health at least 6 and fatigue at most 5. This replaces one adult action, spends 1.2 energy, adds one fatigue and resets familiarity. Feeding and shelter alternate, up to three lessons each. The ordinary model has no training action. In the expensive version the cost is 5 energy.

### Conflict, alternatives and speaking up

On turns 20, 60, …, 980 the survivors are randomly paired. The first animal in each pair decides how to allocate a ration already included in the daily budget. Equal shares leave both balances unchanged. Taking one extra unit by force costs the other one energy and 1.5 health, subject to the original energy cap of 20. One allocation is one opportunity, even if no one proposes force. An aggressive proposal occurs with probability 0.75 when the actor has under 10 total food and 0.35 otherwise. These deliberately stylized probabilities create a conflict to study.

With the new Guilt behavior, the actor spends 0.25 energy if it can keep more than four in immediate reserve. Searching for an equal split succeeds 60% of the time initially, rising by 10 percentage points per past success to 90%. A different creature with the same rule, the next one in the shuffled circle, can call out an unresolved proposal if it can pay 0.25 and keep more than six energy. Half of those calls avert the incident. This is a probability model of finding a substitute or successfully objecting. It does not simulate conversations or establish how well these tactics work in nature. Failure can still result in harm. Encounters use a separate random stream. Acting and witnessing can change the subsequent adult trajectory.

In backup, after the other attempts fail, an actor with the new Guilt behavior can meet the extra demand from its own stored food or from a willing witness with that rule. One unit is transferred, never created. A store must have at least five units beforehand. A witness giving food must have at least six health and eight energy. An actor must have room for the transfer. The other sensitivity runs remove witnessing (no_witness), let agents pay but make every search and call fail (no_solution), or turn encounters off entirely (quiet).

### Pairing and raising young

Only adults still alive at the end with at least four health and six combined food units can pair. Each pair of candidates has a shared random affinity between zero and one. Each candidate ranks the other by that affinity plus the other’s observed score. The highest sum of affinity and both scores is a mutual top choice because one’s own score is constant across possible partners. Match them, remove them and repeat up to three pairs per world. This models scarce opportunities and a common ranking convention. It does not model independent preferences, abstention, courtship or kinship.

In blind the score is zero. Skill uses 0.6 times lessons completed divided by six. Conduct subtracts 1.2 times actual harmful acts divided by allocation opportunities (zero if none). Both adds those terms. Weak uses one quarter of both weights. These are preferences I imposed. Nobody sees the policy label. An act prevented by a witness also improves the initiator’s record. The same founders and affinities are replayed in all five choices. Uniform groups use both.

Each pair has two to four young. Each parent budgets one unit per young, keeping at least four, capped at four young and limited by the parent with fewer resources. Adults retire. For each young creature, random assignment gives one adult the feeding task and the other shelter. Both must succeed for the young to reach independence. Each passes with probability 0.72 plus 0.08 for each relevant lesson, up to 0.96. With transfer set to 0 the benefit vanishes but the record of study remains visible. This distinguishes recognition from useful preparation. No direct child-survival bonus is paid for Guilt. In this version violence during the care period itself is outside the model.

### Generations and uncertainty

The regular mixed group with useful training runs for four reproductive rounds under blind and both. Generation 0 is the founder round. Each independent young creature copies the whole policy of one of its parents at random. Learned skills, reputation and wealth reset. Up to ten young chosen at random start the next cohort in the same initial landscape with a fresh random history. The landscape resets each generation, including depletion. A world with no young remains empty. Retained totals after round four describe who could enter the next cohort. The results combine selection, random loss and population caps.

In totals and rates each parent receives one credit per child. A mixed-policy child can therefore count in two rows. Divide total credits by two for actual children across all policies together. Parent means a founder who raised at least one young to independence. Pair percentages use all entrants unless explicitly conditional. Hungry and hurt mean energy or health below four after a processed action. Offers are initiator opportunities. Force and hits count the same events from opposite sides. Own and help count stored-food alternatives. The tests in analyse.py check event accounting, cohort transitions, and that replaying partner preferences leaves founder behavior unchanged.

Contrasts are A minus B. Each 95% interval uses a paired large-sample estimate across worlds. For each rate, calculate the within-world numerator minus the pooled ratio times the within-world denominator, divide by the mean denominator and apply the unit scale. Take the standard deviation of the differences of those quantities across worlds, divide by the square root of the number of worlds and use 1.96 standard errors. Worlds share initial conditions across comparisons. Later random draws can diverge when behavior changes. Intervals describe simulation variability, without adjustment for multiple comparisons. They say nothing about how credible the invented probabilities are.
