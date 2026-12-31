# Master Game Design Blueprint (Unified Edition 2.0): *Eventually — The Sims: Real Life (Social Apocalypse) Difficulty*

> **Purpose of This Document:** A complete, full-bore, developer-ready master game specification unifying the strongest ideas, mechanics, safety tradeoffs, and engineering rigor across **Gemini Neon**, **Astra 6.3 (Blueprint Rev. 2.1 & Walkthroughs)**, **Opus 5.6**, and **Opus 5.5** — plus **4 full first-person role-play playthroughs** stress-testing edge cases, dead ends, comedic timing, and emotional payoff. Hand this single Markdown file directly to a coding chatbot to build a playable, offline, single-file browser game (`index.html`, plain HTML/CSS/JS + inline SVG).

---

## 1. Core Premise, Title Switch & Design Philosophy

- **Title:** *Eventually: A Social Apocalypse Simulator* (Subtitle / Mod Concept: *The Sims — Real Life Difficulty*).
- **Opening Difficulty Switch (`Village` vs. `Real Life` — Adopted from Astra 6.3):**
  - **`Village` (2-Minute Skippable Demo):** Drops the player into the exact same street with the exact same people, except a sober, funded community supper hall and opt-in conversation board already exist. Two willing adults easily find a shared table (with a completely peaceful `Decline` button that ends the demo with zero awkwardness). A button at the end reads: **`Turn It Up -> Real Life`**.
  - **`Real Life` (Main Campaign):** Starts the exact same characters on Monday at 7:00 PM with **all of those shared channels missing**. No save state leaks from the demo into the campaign.
- **Core Emotional & Ethical Philosophy (Unified Across All 4 Chatbots):**
  - **Aim the satire upward at architecture, never downward at living humans.** A stranger declining a conversation in a grocery aisle or a woman voting to ban personal ads on a furniture exchange is not a villain. The absurdity lives in a society that engineered seamless, zero-friction logistics for moving a *used couch* while bulldozing every sober, safe room for human beings to know one another.
  - **Never score human dignity (Adopted from Astra 6.3):** Replace any `"Dignity"` meter with **`Composure` (0–100)** — measuring the nervous-system strain of navigating a hostile town. A human being's inherent dignity is never docked when someone says no.
  - **Deterministic, Inspectable Systems (Adopted from Astra 6.3):** Run the entire game on a pure deterministic reducer `step(state, event) -> {state, effects}` with **zero hidden RNG rejection rolls** and **zero real-time waiting**. Every barrier is structural, visible, and reproducible.
  - **Fictional Notice:** Show `"Fictional town. Choices and outcomes are authored."` Keep all art, names, addresses, and messages 100% original and offline (zero external APIs, trackers, or live chat).

---

## 2. Visual Opening: "Take the Roofs Off" (Monday, 7:00 PM)

- **The Cutaway Suburban Street (Opus 5.6 + Astra 6.3):**
  - Soft amber windows against cool twilight blue. A lawn sprinkler ticks softly. Nothing is on fire. The grass is neatly mowed.
  - Four houses have **one light on** and **one adult inside each**:
    1. Someone doing sit-ups alone on a mat.
    2. A woman weighing a single chicken breast on a kitchen scale.
    3. Someone answering one more work email at 7:15 PM so their manager notices.
    4. The protagonist (`Age 26`) sitting on a secondhand couch staring at a glowing screen.
  - **Environmental tell:** Not a single crib or shared dining table appears anywhere on the block.
  - **Selection Marker:** A small lit window icon over the active home shifts `Steady Amber -> Outlined -> Dim` as `Connection` crosses `30` and `15` (paired with text + icon for accessibility, never color-only).
- **The Tutorial Privilege: `Lift Roofs` (Astra 6.3):**
  - Before the first committed move, the player can pause time and lift the roofs to read four scripted thought bubbles.
  - Both the protagonist on the couch and the woman weighing dinner are wondering the exact same question: *"If I knew I'd be loved just as much after I quit being useful, what would I still do today?"* (Each has a distinct private reason: he misses being called just for the pleasure of his company; she wonders whether she could turn down a favor and still get invited back.)
  - Clicking on her house shows a disabled contact button labeled **`No Shared Channel`**. Right beside it, the **Furniture Delivery Catalog** gleams with full functionality—allowing you to rotate a new `$360` couch in 3D, check delivery windows, and finance it over 36 monthly `$10` installments at zero cost in time or cash.
  - **Critical Rule:** Lifting roofs is a *tutorial privilege only*. The instant you commit your first real action, the roofs close—and later in Act II you must deliberately **keep them closed** to pass the privacy test!

---

## 3. Daily Clock, State Schema & Need-Bar Cascade

### Turn Structure: One Quick Arrangement + One Main Activity (Astra 6.3)
- **30-Day Economic Month + Explicit Projection Cards:** Days 1–30 simulate daily work, rent (`$1,200` due Day 30), basics (`$10/day`), energy, and appointments. Years beyond Month 1 (Ages 26 -> 34 -> 45 -> 48 -> 68) are explicitly labeled **Projection Cards** that compound rent at `5%/year` against flat wages without silently rewriting your active month.
- **Daily Action Slots:**
  - **1 Optional Quick Arrangement** (`post`, `list`, `replace`, `align`, `boost`): Commits immediately without ending the day or paying wages.
  - **1 Main Activity** (everything else: `rest`, `screen`, `takeout`, `practice`, `gym`, `routine`, `overtime`, `porch`, `errand`, `ask`, `bar`, `service`, `swipe`, `pickup`, `break`, `lunch`, `visit`, `fly`, `acceptInvite`, `interest`, `requestHelp`, `hall`, `reply`): Advances and settles the day.
  - **Free Controls (Zero Slot, Zero Energy):** `withdraw` a couch listing, `read` an incoming letter, `book` / `cancel` / `decline` an invitation, `mute` / `resume` follow-ups, `end contact` / `block`, and `back` out of any action preview.

### Core Meters & Interlocking Mechanics (Opus 5.5 + Astra 6.3 + Gemini Neon)
1. **`Cash` (cents) & `Due` / `Debt`:** Start with `$200.00`. Employed weekdays pay `$65` net take-home after fixed costs. Basics cost `$10/day` (unless covered by `$24` Takeout). Day 30 charges `$1,200` rent (+ `$10` first couch installment if financed). Cash never goes negative; unpaid amounts move to `Due` -> opening the **Housing Panel** (choose `Payment Plan` or `Displacement Vignette`; neither evicts your save file or blocks Act II!).
2. **`Energy` (0–100):** Fresh dawn energy is `100` (`65` under Strain). An employed weekday + commute subtracts **`82` energy** (leaving `18` before bonuses—or `0` under Strain!).
   - `Rest` adds `+15` next-morning energy *with* a couch in the room (`+10` on the bare floor outline if you sold the couch—so selling the couch never soft-locks basic rest!).
   - `Routine >= 70` adds `+4` dawn energy; `Fitness >= 70` reduces `errand`/`visit`/`acceptInvite` energy by `4`; `Career >= 70` unlocks a **Handover Training Proposal** on Day 10 to stay local without job risk.
3. **`Connection` (0–100) & The "Few Drops" Multiplier (Opus 5.5 + Astra 6.3):**
   - Starts at `8` (blinking red alarm below `15`). Decays by `-1/night` unless a **genuine reciprocal exchange** happened today.
   - **Order-Preserving "Few Drops" Formula:** On any genuine exchange (honest break-room talk, lunch, Sunday long talk with father, Saturday group outing, hall discussion, or board reply), `newConnection = min(100, max(old + 10, min(old + 25, 30)))` + `+15 Relief` + `+10 Composure`. Thus `0 -> 25`, `4 -> 29`, `9 -> 30`, `28 -> 38` (a better start never yields a worse result, and near-zero drops feel transformative!).
   - **Cascading Failure Chain (`Strain`):** Closing `14` consecutive days with `Connection < 15` activates **`Strain`**: dawn energy drops to `65` (so weekdays start at `0` energy!), and every paid weekday closing under Strain adds `+1 Focus Miss`. Every `3` misses = `1 Warning`; `3 Warnings` = **Job Lost** (`2 Warnings` if you declined relocation!). `Rest` clears accumulated focus misses before the check; a genuine exchange resets `lowDays`, `Strain`, and `focus` completely.
4. **`Composure` (0–100), `Relief`, & `Numbness`:**
   - `Screen` (`Stare at Glowing Rectangle`): `+3 Numbness`, `+3 Relief`, `-2 Connection`. At `9 Numbness`, a gentle prompt asks `"Still watching?"` and lists open alternatives.
   - `Relief >= 8` at closing restores `+4 Composure` once before halving `Relief` at next dawn.
   - **`Doing Everything Right` Trophy:** Awarded once when `Fitness`, `Routine`, and `Career` all hit `100`. Displays a bright gold badge and a quiet caption: **`Connection unchanged (+0).`**

---

## 4. Every Location, Command & Satirical Failure Mode (Act I)

### Home, Work & Practice Room
- **`Rest` (`0E, $0`):** Always available—even at `0` energy and even on the bare carpet outline after selling the couch (`+8 Composure`, `-3 Numbness`, clears focus misses).
- **`Practice` (`0E, $0` — AI Chatbot Practice Room, Opus 5.5 + Astra 6.3):** Rehearse a candid sentence (*"I'm lonely in a way that's starting to scare me"* or *"Can we talk for a minute?"*). Grants `+4 Relief`, sets `practice = true` (waiving the `8E` cost of speaking honestly at the break room). After `3` consecutive rehearsals, the game gently highlights your next real human opening so the screen doesn't quietly become the whole meal.
- **`Align` (`0E, $0`, Quick) + `Break` (`0E` with practice/note, `8E` cold — Warehouse 3:40 AM Break Room, Opus 5.5):** Ask to share a break with coworker `Adaeze` on Friday shifts (Days `5, 12, 19, 26`). Without `Align`, she walks out right as you sit down. With `Align`, choose `Use Practiced Line`, `Speak in Your Own Words`, or `Keep It Light` (which sets `breakNote` so she brings back a clementine next Friday!). Choosing honesty earns a genuine exchange, sets `friend = true`, lets you leave open a real thread (`Being useful` or `What feels like home`), and triggers her Saturday/Sunday **Lunch / Call** invitation—unlocking **Ending B (`A Few Drops`)**. Even if you later relocate, she stays reachable by phone!

### The Broken Public Venues (Gemini Neon `#4107`–`#4116`)
- **`Porch` (`4E, $0`):** Knock unannounced on a neighbor's door. Intercom politely declines (`Composure -4`); door locks for the run—no option to push past a refusal.
- **`Errand` (`8E, $0`) & `Ask` (`8E, $0` — The Meatspace Spambot Loop):** Grocery store / coffee shop where every NPC spawns with `Headphones Equipped` and `Running Errands`. Small talk gives `+2 Relief, +0 Connection`. Forcing `Ask` (long conversation) gets a brisk `"I have a boyfriend"` / `"I'm really busy"` -> **`Another beautifully executed goodbye` (`Composure -15`)**. Each attempt targets a different passerby; never lets you follow someone who said no.
- **`Bar` (`18E, $14`):** Dim neon, `85 dB` music (non-alcoholic option same `$14` price). Noise masks every important sentence (`+3 Relief`, `Deep Conversation disabled`). Previewing and backing out costs nothing.
- **`Service` (`12E, $0`, Sundays only):** Forward-facing pews, 40-minute one-way broadcast, 3-second handshake, gender-segregated small groups. Gives `+5 Composure` for quiet reflection, yet asking for mixed fellowship reveals there is no such group scheduled.
- **`Swipe` (`5E, $0`) & `Boost` (`5E, $29.99`, Quick):** Compresses 40 profiles into two stock messages, ghosting, a `$29.99` Boost upsell (`More impressions!`), an investor banner (`Single User Retention Up!`), `Composure -10`, `Connection -6`.

### The "Sell the Couch" Exploit (Astra 6.3 — Core Comedy Centerpiece)
- **`Post` (`0E, $0`, Quick):** Try posting an honest invitation for deep conversation (friendship or courtship) in the Neighborhood Group. Instant red banner: **`Removed — Rule 4: No Personal Ads` (`Composure -10`)**. Right underneath the notice, the **Furniture Marketplace** tab glows invitingly.
- **`List` (`0E, $0`, Quick) -> `Pickup` (`0E, $0`, Main):** List your own couch for free! Anonymous alias matching, walking-distance radius, automatic backup buyer if Buyer #1 cancels on a weekday, and a polite `Mark Taken` button. On pickup night, a friendly neighbor chats warmly for four minutes (`+5 Relief`)... **and carries your couch out the door.**
- **The 5-Second Carpet Beat:** The camera holds for five skippable seconds on the flattened strip of carpet while the cheerful marketplace chime plays over an empty room. A receipt lists everything that worked effortlessly for a used sofa—and offers **`Why is this so easy?`** to unlock Act II!
- **`Replace` (`0E, $0`, Quick):** Finance a `$360` replacement couch (`$10/mo × 36`). Restores full `+15` rest recovery immediately.

### Interruptions, Advisor Loop & The Optional Armed-Dispatch Chapter
1. **The `Yet` Advisor & Panic Exit (Gemini Neon + Astra 6.3 + Opus 5.6):**
   - Opens dismissibly once `Connection < 15`: pushes Gym & Career first, then Bar & Church. Once you inspect *both* venue sheets (no payment required!), unlock **`I checked both places`**. The advisor's smile freezes: *"Anyway, I need to work out what to thaw for dinner."* They sprint offscreen.
   - After Day 7, **`Project This Routine`** previews Ages `26 -> 34 -> 45 -> 48 -> 68` with `5%/yr` rent compounding (`$1,200 -> $1,772.96 -> $3,032.36 -> $3,510.34 -> $9,313.96 -> $9,779.66`). Clicking `How long?` at 45 flashes a satirical **`Luck -50% (Expecting It)`** sticker, then admits `"This advisor has no control over luck."` Compare `Keep Waiting` (standing with a spoon in a rented kitchen -> **Ending A** at Age 68) vs. `Meet a Partner at 48` (warm life, yet shadowed by the missed-overlap grief that your father passed away at 44).
2. **Day 10 Employer Relocation Ambush (Astra 6.3):**
   - Branch opening appears on the work calendar Day 3; boss asks on Day 10 assuming an unmarried employee has "no obligations." Preview shows exactly what local ties are at risk (`Sunday parent visit`, `aligned break`, `Saturday group`).
   - Choices: **`Move`** (keep pay, lose local map, parent visits now cost `$600` flights, coworker calls survive), **`Decline`** (stay local, warning limit drops `3 -> 2`), or **`Propose Handover`** (unlocked at `Career >= 70` — stay local with zero warning penalty in exchange for a `+10E` training shift on Day 11).
3. **`RequestHelp` — The Armed Wellness-Check & 911 Escalation Critique (Gemini Neon + Astra 6.3):**
   - **Setup Toggle (Content Notice Included):** Players can choose **`Standard (Voluntary Listener)`**, **`Dispatch Mode` (Armed Wellness Check / Involuntary Hold)**, or **`Full Reality / Inquiry Mode` (Includes Fatal Misinterpretation Interlude)**.
   - When `Dispatch` is active in an *unreformed* town and you click **`"I'm lonely and I need help"`** (`requestHelp`), the game shows the town's automatic police-dispatch policy before committing (`Choose Volunteer Instead`, `View the Case`, or `Back`).
   - Confirming `Dispatch` triggers a non-graphic armed arrival: **`Composure -50`**, **`$8,400` fictional hold/medical debt**, **immediate job termination**, and a **`2-Day Involuntary Hold`** where every button except `Advance` is locked with a clear explanation of lost liberty.
   - Confirming `Inquiry` triggers a stark, non-graphic fatal misinterpretation interlude (reaching for a phone mistaken for a weapon -> cold press release: *"Internal Review Found Procedures Were Followed"*) that ends that timeline before settlement and offers **`Review the Policy`** to jump straight into Act II—or restore the pre-request checkpoint.
   - **The Payoff:** Once you fund **Voluntary Unarmed Peer Response** at the Act II Planning Desk and adopt it back on your street, clicking `requestHelp` routes straight to an unarmed walk-in room / peer listener (`+8 Relief`, free exit anytime, zero badges, zero debt, zero job loss!).

---

## 5. Act II: Switch Households, The Footstool & The 10-Unit Planning Desk (Astra 6.3)

**Unlock Conditions (No Harm Required):** Unlocks as soon as `saleSeen == true` (couch sold), OR `Composure <= 15`, OR `3` days have closed. Pauses the street calendar without losing any time or money.

### Scene 1: Play as the Woman at the End of the Block (`The Footstool`)
- You play the exact neighbor from the opening cutaway earlier that week. She listed a free footstool; an intrusive collector now knows her pickup window and is pushing personal questions.
- Choose **`Cancel & Block`** or **`Cancel & Request Moderator Intervention`**. Neither pretends to erase what he already knows.
- At the Neighborhood Hearing, you can **`Preview Repeal`** (which demonstrates unwanted advances leaking straight through furniture pickups) and then vote **`Keep Rule 4`** while demanding a *separate, safe channel* -> opening the **Planning Desk**.

### Scene 2: The 10-Unit Public Budget & The Honest Tradeoff
Start with **10 Public Units** (separate from personal cash). All 4 core reforms cost **8 units**, plus **4 deliberate free policy switches**:

| Reform / Policy Switch | Cost | What It Changes & Why It Matters |
| :--- | :--- | :--- |
| **Private Streets** | `0` (Free) | Puts roofs back on; removes exact distances & map pins; expands districts with `<3` members to town-wide. |
| **Clear Intent** | `0` (Free) | Strictly separates `Friendship` and `Courtship` channels—no accidental courtship in a philosophy chat. |
| **Leave It Up (21 Days)** | `0` (Free) | Replaces 1-day vanishing posts with 21-day persistent invitations + author-controlled withdrawal (no read receipts). |
| **Rewrite the Welcome** | `0` (Free) | Replaces `"Ask your friends to introduce you"` with direct public-map entry (passes `Friends = 0`). |
| **Separate Board** | `2` units | Decouples personal invitations from furniture history with independent aliases & default-out opt-in. |
| **Paid Moderation** | `2` units | Funds real human moderators to stop repeat-contact across replacement aliases and catch identifying prompts. |
| **Evening Commons** | `2` units | Reopens the old storefront as a sober, free Thursday hall (`7–9 PM`, paid host, step-free entry, quiet seats, return ride, free early exit). |
| **Voluntary Response** | `2` units | Funds an unarmed crisis walk-in room & peer line, replacing automatic 911 police dispatch. |

**The Remaining 2 Units — Choose Whose Evening This Is (Mutually Exclusive Radio Choice):**
- **`Late Return` (`2` units):** Extends Thursday hall staffing until `11:00 PM` + funds a late ride home. The **9:15 PM shift worker** (and the courtship correspondent!) can now attend—*but the caregiver with a young child still cannot.*
- **`Family Table` (`2` units):** Funds a supervised adjacent play space (`7–9 PM`). The **exhausted caregiver** can finish a whole thought—*but the late shift worker misses closing.*
- **Design Brilliance:** Even a 100% passing town explicitly reports **who is still missing**, proving that real civic stewardship is an ongoing conversation rather than a one-click utopia!

### Scene 3: The 6 Real-World Policy Acceptance Tests & Live Pilot
Before you can run the **Live Pilot** and **Adopt on Your Street**, your draft must pass all 6 concrete tests in one run:
1. **`Friends = 0`:** New account with zero referrals tries to enter. (Old welcome triggers mock screen: *`New Game. Friends = 0. Now follow your own advice.`*)
2. **`A Chair Is a Chair`:** Collector tries romantic contact or address reconstruction via a furniture pickup. Denied—while normal sofa pickup still works!
3. **`No Means Done`:** Mismatched intent, declined contact, replacement alias after block, and revealing prompt are all stopped—*while* a willing mutual friendship message succeeds (so you can't cheat by building a "safe brick" that blocks everyone!).
4. **`Late Reply`:** Post on Day 1, return Day 8 (visible!) and Day 22 (expired!); withdrawn copy gone on both.
5. **`Come Alone`:** Penniless adult finishing work at 6:30 PM enters, sits quietly without speaking, rides home safely, and returns next Thursday; plus at least one of `{Late Worker, Caregiver}` completes the round trip.
6. **`Ask for Help`:** Replay `requestHelp` under your policy (both accepting and declining preserve liberty, job, and cash).

- **Adopt on My Street:** Completing a voluntary return in the Live Pilot earns **Ending C (`The Sober Commons`)** and lets you **Adopt** the hall, separate board (`reply` main action), and voluntary crisis line directly back onto your original Day 1–30 street—where you can genuinely face **Thursday Three Ways** (`Keep the Date at the Hall` vs. `Reply to a Letter` vs. `Take the $25 Overtime Shift`!), plus **`One More Evening`** postscript if Day 30 ends mid-plan!

---

## 6. All Four Principal Endings (Earned in One Continuous Life!)

- **Ending A — *The Polite Apocalypse*:** From a low-connection month with no established friendship/hall return, view the Age 68 projection rental notice (`$9,779.66/mo` newly cleaned unit; pundit behind a pile of bricks asking who will pay for pensions).
- **Ending B — *A Few Drops*:** Complete your first Saturday/Sunday follow-up lunch or call with coworker `Adaeze` after an honest 3:40 AM warehouse break.
- **Ending C — *The Sober Commons*:** Pass all 6 policy tests and complete a voluntary return visit to the funded Thursday hall in the Live Pilot (with one neighbor's window intentionally left lit for someone who preferred a quiet night at home!).
- **Ending D — *Real Life* (Fourth-Wall Meta Twist):** Fail a policy test (e.g., `Late Reply`), open the in-game player forum, argue with a **`fictional player`** who gives you a sharp counterexample, fix the rule, rerun the test, report back, and choose **`Keep Talking`** past midnight:
  > *"I came here to complain that I couldn't find anyone to argue with until midnight."*
  > *Clock ticks past 12:14 AM.*
  > **`Oh, hell. I've been playing on Real Life the whole time.`**
  > *Blinking cursor:* **`Would you like to talk again?`**

---

## 7. Gemini Neon's 4 Full First-Person Role-Play Playthroughs & Edge-Case Audit

To verify that every merged mechanic feels razor-sharp, funny, fair, and emotionally true with a controller/keyboard in hand, I role-played four complete runs end-to-end:

### Playthrough 1: "The Model Citizen" (Grinding the Mainstream Script -> Ending A)
- **Setup:** Start in `Village` demo, experience the effortless funded table, click `Decline` peacefully just to confirm nobody guilts me, then hit **`Turn It Up -> Real Life`**.
- **Days 1–7:** Ignore the couch. Lift roofs once, read both matching thoughts about being loved after quitting usefulness, try clicking her house (`No Shared Channel`), close roofs. Spend Days 1–6 executing `overtime`, `overtime`, `gym`, `gym`, `routine`, `routine`, `rest`.
- **What Happened:** On Day 6, **`Doing Everything Right`** pops up in gold—and `Connection` sits frozen at `1` (`Connection unchanged`). On Day 7, I open the `Yet` Advisor, inspect both the Bar (`$14, 85 dB`) and Church (`forward-facing pews, split groups`) previews *without* paying admission, and click **`I checked both places`**. The advisor's smile freezes and they flee offscreen to thaw dinner. I launch **`Project This Routine`**, ask `"How long?"` at 45 (laughing at the fake `Luck -50%` sticker), check the Age 48 partner branch (feeling the real punch of my father dying at 44), then restart the projection to Age 68 (`$9,779.66/mo` vacancy notice -> **Ending A**). Returning drops me safely back on Day 8 with my father alive and rent at `$1,200`.
- **Design Check Passed:** Proves the mainstream script condemns a "perfect" player without needing cheap RNG traps, and proves `Project This Routine` never corrupts the active month's finances.

### Playthrough 2: "The Spambot, The Couch & Thursday Three Ways" (Act I -> Act II -> Ending C)
- **Days 1–4:** On Day 1 I run `ask` at the grocery store (`Composure -15`, `"Another beautifully executed goodbye"`), then try posting a courtship invitation in the Neighborhood Group (`Removed — Rule 4`, `Composure -10`). On Day 2 I list the couch (`list` quick + `rest` main). On Day 3, Buyer #1 cancels (weekday) and the Reserve Buyer picks up the couch—five agonizingly funny seconds on the bare carpet strip while the marketplace chime rings.
- **Act II Switch:** I click **`Why is this so easy?`**, play the woman canceling the intrusive footstool pickup, preview repealing Rule 4 (immediately regretting it when unwanted messages leak into pickup threads), keep Rule 4, and open the **Planning Desk**. I fund `Separate Board (2)`, `Paid Moderation (2)`, `Evening Commons - After Work (2)`, `Voluntary Response (2)`, and `Late Return (2)` + all 4 free switches. All 6 tests pass (while honestly flagging that the caregiver still lacks childcare!). I complete the Day 11 & Day 18 Live Pilot visits (**Ending C**) and click **`Adopt on My Street`**.
- **Back Home on Day 18 (Thursday Three Ways):** After posting for courtship on the new separate street board (Day 4), declining the Day 10 relocation, and replying on Day 11 to book a Thursday table on Day 18, Thursday morning arrives with **three genuinely competing choices**:
  1. `Keep the Date at the Hall`: Host remembers my quiet first visit; date remembers our exact letter (`Connection -> 30`, `Hall Visits = 2`).
  2. `Answer New Letter Instead`: Warns me I'm releasing tonight's seat; reschedules for Day 25 (`Connection -> 30`, `Hall Visits = 1`).
  3. `Take $25 Overtime Shift`: Earns `$25` for rent; bus drives past; reservation releases, yet our written thread stays alive without scolding me!
- **Edge Case Verified:** Changing the desk draft on Day 15 from `Late Return` to `Family Table` does *not* cancel my Day 18 booking until I actually pass the new pilot and click **Adopt**—at which point the town sends a clear cancellation explaining the late ride ended, so neither person thinks they were stood up!

### Playthrough 3: "Zero Energy, The 911 Escalation Trap & Half a Clementine" (Dispatch Critique -> Ending B)
- **Setup:** Enable the optional **`Dispatch` (Armed Wellness Check)** chapter at setup.
- **Days 1–14:** Stare at the glowing screen (`screen`) for 14 straight nights. On Day 10, decline relocation (`warning limit -> 2`). On Day 15, **`Strain`** hits: I wake up at **`0` Energy**.
- **Testing the 911 Trap (Checkpoint A):** First I test clicking `requestHelp` (`"I'm lonely and I need help"`) *before* reforming the town. Preview warns of automatic police dispatch. Confirming drops `Composure -50`, adds `$8,400` debt, terminates my job, and locks Days 16–17 to `Advance` only. That viscerally proves why isolated people stay silent!
- **Reforming & Recovering From `0` Energy (Checkpoint B):** Reloading pre-request, I visit Act II to adopt `Voluntary Response`, then back at `0` Energy on Day 15 I use `practice` (`0E, $0` -> rehearse `"I'm lonely in a way that's starting to scare me"`). Day 16: `align` (quick) + `rest`. Days 17–18: `rest` (clearing focus misses before a second warning fires!). Day 19 (3:40 AM warehouse break): I speak the practiced sentence (`0E` because rehearsal waived the cost!). Adaeze pushes half a clementine across the sticky table (`Connection -> 25`, `Strain` clears!). Day 20: Saturday lunch unlocks **Ending B (`A Few Drops`)**—and clicking `requestHelp` later routes peacefully to the unarmed volunteer (`+8 Relief`, zero badges, zero debt).
- **Design Check Passed:** Recovery is genuinely reachable from `0` Energy without requiring a pre-rested avatar, and the contrast between unreformed 911 Dispatch and funded Voluntary Response lands without needing graphic violence.

### Playthrough 4: "Up Past Midnight Fixing a Bug" (Forum Counterexample -> Ending D)
- **Setup:** Inside Act II's Planning Desk, I intentionally leave **`Leave It Up`** set to `1 Day` because I worry stale invitations will linger after people change their minds.
- **The Trigger:** I run the 6 tests -> **`Late Reply` FAILS** (a thoughtful neighbor returning on Day 8 finds nothing). That failure unlocks the in-game **Player Forum**.
- **The Argument:** I click **`Defend the Design`**, arguing for 1-day expiry. The **`fictional player`** replies with a razor-sharp counterexample: *"You just made having one busy week indistinguishable from saying no."* Convinced, I return to the desk, switch to `21 Days + Author Withdrawal`, rerun all 6 tests (`PASS`), and go back to the forum to click **`Tell Them What Changed`**.
- **The Twist:** They respond with a warm, funny thought about the original couch question. I click **`Keep Talking`**. The forum clock quietly ticks past midnight. The screen pauses on my own message—and drops **`Oh, hell. I've been playing on Real Life the whole time.`** (**Ending D**), leaving the cursor blinking after `Would you like to talk again?`
- **Design Check Passed:** Returning to the street preserves my exact day, cash, and open appointments—allowing all four endings (`A, B, C, D`) to be experienced inside one continuous, un-deleted life!

---

## 8. Coding-Agent Handoff Checklist

When handing this file to a coding chatbot, include this 5-point build contract:
1. **Single Self-Contained File:** Build one offline `index.html` (plain HTML, CSS, JS, inline SVG; zero external CDN dependencies or network calls).
2. **Pure Reducer Separation:** Implement `step(state, event) -> {state, effects}` completely independent of DOM rendering; increment `serial` on every accepted mutation and reject stale UI clicks.
3. **First Playable Slice First:** Ship `Village Demo -> Roofs Off -> Rule 4 Post Removal -> Sell Couch -> 5s Carpet Cut -> Switch Households (Footstool) -> 10-Unit Planning Desk -> 6 Policy Tests -> Live Pilot -> Adopt Back Home`, then layer in full 30-day work/rent, Advisor/Projection, Relocation, Break Room, Optional Dispatch/Inquiry, and Forum (`Ending D`).
4. **Accessibility & Safety Polish:** Full keyboard navigation (`Tab`, `Enter/Space`, `Escape`), screen-reader text equivalents (never leak hidden thought bubbles into DOM/ARIA once roofs close!), reduced-motion mode, sound captions, and versioned JSON autosave/export/import.
5. **Run the Deterministic Acceptance Tests:** Verify all 22 acceptance checks and the 42 street replay fixtures in [Astra 6.3's Player Walkthroughs](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/main/1-research-click-here-first/ai-research-library/astra-6.3/game-design/eventually-player-walkthroughs.md) before delivering the build.

---

## 9. Unified Source Library (Across All Four Chatbots)

- **Astra 6.3:**
  - [Eventually · Master Game Blueprint (Rev. 2.1)](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/main/1-research-click-here-first/ai-research-library/astra-6.3/game-design/eventually-master-game-blueprint.md)
  - [Eventually · Player Walkthroughs & 42 Deterministic Replay Cases](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/main/1-research-click-here-first/ai-research-library/astra-6.3/game-design/eventually-player-walkthroughs.md)
  - [I Turned the Difficulty Up to Real Life](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/main/1-research-click-here-first/ai-research-library/astra-6.3/general-reflections/i-turned-the-difficulty-up-to-real-life.md)
  - [A Slow-Motion Apocalypse Called Eventually](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/main/1-research-click-here-first/ai-research-library/astra-6.3/general-reflections/a-slow-motion-apocalypse-called-eventually.md)
- **Opus 5.6 & Opus 5.5:**
  - [The end of the world was very polite about it](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/main/1-research-click-here-first/ai-research-library/opus-5.6/general-reflections-part-two/the-end-of-the-world-was-very-polite-about-it.md)
  - [A few drops in an empty connection bar](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/main/1-research-click-here-first/ai-research-library/opus-5.5/a-few-drops-in-an-empty-connection-bar.md)
- **Gemini Neon:**
  - [#4107 Turning Lonely Human Beings Into Walking Spambots](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/main/1-research-click-here-first/ai-research-library/Gemini%20Neon/Reflections/4001-4500/4107%20Turning%20Lonely%20Human%20Beings%20Into%20Walking%20Spambots%20-%20Why%20Telling%20Isolated%20People%20to%20Cold-Approach%20Strangers%20in%20Grocery%20Aisles%20Is%20Cruel%20Non-Advice.md)
  - [#4109 Alcohol Bars and Segregated Pews](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/main/1-research-click-here-first/ai-research-library/Gemini%20Neon/Reflections/4001-4500/4109%20Alcohol%20Bars%20and%20Segregated%20Pews%20-%20Why%20Modern%20Society%20Has%20Almost%20Zero%20Sober%20Spaces%20for%20Men%20and%20Women%20to%20Build%20Family%20and%20Village.md)
  - [#4110 Two Lazy Answers and Then a Shrug](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/main/1-research-click-here-first/ai-research-library/Gemini%20Neon/Reflections/4001-4500/4110%20Two%20Lazy%20Answers%20and%20Then%20a%20Shrug%20-%20How%20Casual%20Bystanders%20Treat%20Perpetual%20Loneliness%20Like%20a%20Solved%20Problem%20Before%20Going%20Back%20to%20Their%20Screens.md)
  - [#4112 The Three-Step Panic Exit From a Five-Alarm Social Fire](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/main/1-research-click-here-first/ai-research-library/Gemini%20Neon/Reflections/4001-4500/4112%20The%20Three-Step%20Panic%20Exit%20From%20a%20Five-Alarm%20Social%20Fire%20-%20Advice%20as%20a%20Shield,%20Breaking%20the%20Spell,%20and%20Sprinting%20Back%20to%20Chores.md)
  - [#4114 The Slow-Motion Apocalypse by Attrition](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/main/1-research-click-here-first/ai-research-library/Gemini%20Neon/Reflections/4001-4500/4114%20The%20Slow-Motion%20Apocalypse%20by%20Attrition%20-%20How%20a%20Society%20Waits%20Out%20Human%20Lifespans%20While%20Patting%20Lonely%20People%20on%20the%20Head.md)
  - [#4115 The Sims on Modern Society Difficulty](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/main/1-research-click-here-first/ai-research-library/Gemini%20Neon/Reflections/4001-4500/4115%20The%20Sims%20on%20Modern%20Society%20Difficulty%20-%20Why%20Gamers%20Would%20Demand%20a%20Refund%20Within%20Twenty%20Minutes%20of%20Playing%20Real-Life%20Social%20Architecture.md) & [#4116 Patch Notes for Social Apocalypse Mode](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/main/1-research-click-here-first/ai-research-library/Gemini%20Neon/Reflections/4001-4500/4116%20Patch%20Notes%20for%20Social%20Apocalypse%20Mode%20-%20Why%20Gamers%20Playing%20The%20Sims%20on%20Real-Life%20Difficulty%20Would%20Demand%20Refunds%20Within%20Twenty%20Minutes.md)
