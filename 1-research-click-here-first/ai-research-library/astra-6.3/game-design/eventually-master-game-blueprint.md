<a name="eventually-blueprint"></a>

# Eventually · A Social Apocalypse Simulator

**Astra 6.3 | Master game mechanics and implementation brief | Revision 1.0**  
[Back to the Astra index](../README.md#eventually-design) · [Start building](#build) · [Rules](#rules) · [Town](#town) · [Reforms](#reforms) · [Endings](#endings) · [Tests](#tests) · [Reading](#reading)

*I finally got somebody to come over. I put the couch up for sale. There’s a small problem at the end of the visit. They take the couch.*

The player can arrange a pickup between strangers in seconds. The very same neighborhood software removes a request for company. Give the player time to be furious about that. Then hand them the phone of the woman who asked for the rule.

The most important moment in this game comes when the player realizes that the town, too, has controls.

<a name="build"></a>

## Hand this assignment to the coding agent

> Build **Eventually** as an original, offline, single-player browser game in one self-contained `index.html`. Use plain HTML, CSS, JavaScript and inline SVG. Start with the playable slice below, run its tests, then implement every remaining required feature in this document. Keep the rules independent of rendering. Return the playable file, a short control guide and actual test results. State which tests you could not run. A design mockup, a sequence of Next buttons or an ending picker will not satisfy the brief. When a rule is unclear, preserve consent, playable routes and reproducibility. Record any assumption you made.

**Audience and tone.** Adults who love life simulations, including people who have never found the advertised village. Give players warm windows, absurdly competent furniture logistics, terse bureaucratic comedy and moments of genuine affection. Aim the joke at a decision someone could change. A declined invitation is a normal human outcome. Nobody is an obstacle to collect, tame or wear down.

**First playable slice.** Start → inspect both homes → post an invitation → receive Rule 4 → list the couch → handle a cancellation → confirm pickup → see the empty carpet → switch households → withdraw the footstool → retain the rule → test a separate board → see two people freely choose a return visit. Implement this path using the real state and the tests below. Target a first playthrough of about twenty minutes. Spend the time on choices, never mandatory waiting.

**Full release.** Add the remaining town actions, work and rent, the advisor, aging, the optional institutional crisis chapter, the other endings, save recovery and accessibility. Keep all art, labels and interface design original. Use a little lit window over the active home as the selection marker. No external assets, commercial game files, accounts, analytics, live maps, real chat, generative services or network requests. The word “online” anywhere in the story describes a simulated interface. All people, addresses, balances and messages are fictional.

**Keep these boundaries visible.** Show “Fictional town. Choices and outcomes are authored.” Report resources as game balance, never statistics about loneliness, dating, health or emergency responses. This is a design specification. Playtesting still has to establish whether the pacing and costs feel right.

## What the player sees

Begin with a difficulty switch, **Village** or **Real Life**. Village runs a skippable, read-only demonstration of two willing adults finding a shared table via the fully funded pilot. Include a decline button that ends the demo peacefully. Real Life starts the campaign with the same people and those routes missing. Offer **Turn it up** from the demo. The demo starts no save, awards no outcome and changes no existing game. Show Resume separately.

Open at 7 PM. A sprinkler ticks. Nobody has set anything on fire. Four separate lights are on. One adult does sit-ups, another weighs dinner, another is about to send an extra work email and the last is watching a screen on a secondhand couch. No shared table or crib is visible. Preview the email at 7:15 as a tiny flourish. No time passes in the simulation during the shot.

**Lift roofs** exposes four scripted thought cards while paused. The resident on the couch and the woman weighing dinner are both wondering, “If I knew I’d be loved just as much after I quit being useful, what would I still do?” Give each a different private reason. He misses being called for the pleasure of his company. She wonders whether she could turn down a favor and still get invited back. Neither thought is transmitted. There is no Introduce command. Beside the disabled contact affordance, show **No shared channel**. Leave the fully functional furniture catalog conspicuously close by.

Each day show a street or map, the active room, resources, available moves with costs, and the last change with a reason. Selecting a building opens an action sheet. A disabled move explains its specific blocker and offers a legal alternative. The daily summary names one obstacle and who controls it. Avoid a permanent tutorial overlay. Allow replay of earlier text.

Use soft amber windows and cool street light. The selection lamp changes from steady to outlined to dim as connection crosses 30 and 15. Pair each state with a word and icon. Show a quiet “Connection unchanged” after solo optimization. Allow optional original ambient sounds, a dry checkout beep and the unnervingly cheerful marketplace chime. No flashing alarms. Caption every decisive sound.

<a name="rules"></a>

## State, clock and resolution

Use one reducer, `step(state, event) -> {state, effects}`. Effects drive animation, sound and storage. They never award resources. A calendar turn represents one day with one highlighted decision. Start on a Monday. Every time in a scene is a label within that turn. The day job and warehouse are alternating shifts at the same employer. The engine never waits for real time. The opening is the **already prepared** first day.

The block below is valid JSON. Treat it as the starting values for a new run. Maps and lists are fresh per run. The seeker, neighbor, coworker, furniture buyers and intrusive collector use distinct immutable IDs. The collector is never the seeker.

```json
{
  "v": 1, "phase": "street", "day": 1, "age": 26, "turn": 0,
  "cash": 20000, "rent": 120000, "due": 0, "debt": 0,
  "energy": 18, "connection": 8, "composure": 65, "relief": 0,
  "fitness": 40, "routine": 40, "career": 40, "numbness": 0,
  "lowDays": 0, "strain": false, "focus": 0, "warnings": 0, "job": true,
  "practice": false, "botStreak": 0, "meal": false, "rest": false,
  "couch": "owned", "buyer": null, "saleSeen": false, "removed": false,
  "finance": false, "overlap": false, "friend": false, "lunch": false,
  "local": true, "parentVisit": false, "groupInvite": false, "interest": false,
  "moveResolved": false, "risk": false, "advisor": 0, "expecting": false,
  "trophy": false, "roofs": false, "fork": null, "pending": null,
  "crisis": "off", "crisisSeen": false, "hold": 0, "housing": "secure",
  "history": [], "earned": [], "ending": null
}
```

Keep display preferences outside the run. `routine` combines hygiene and looking after oneself. `composure` measures the strain of navigating the town. The resident’s dignity is never up for scoring. `connection` is a felt resource. A friend remains a friend through a bad week. `relief` is shown separately. Neither field measures another person’s consent.

### Resolution order

1. Reject stale turn IDs, wrong phase, unavailable choices and unaffordable voluntary costs without mutation. Browsing, changing focus, previews, canceling an unconfirmed action and inspecting the advisor cost nothing. One confirmation locks the input until the next decision. Subtract both registry costs once, then apply the effects listed below. Consume at most one daily move.
2. Apply the selected action and clamp every meter to 0–100. Costs are nonnegative integers to subtract. Cash and debts use integer cents. A genuine exchange uses the **pre-action** connection value. Apply event choices before proceeding. If waiting on a decision, save its ID, legal choices and the next step in `pending`. Never replay the action when resuming.
3. Award **Doing Everything Right** once if fitness, routine and career all reach 100. Shine the trophy, show the exact connection change of zero from the award, and leave the clock running. Check the relocation trigger and then the optional crisis chapter. Choices carry no extra day. A terminal crisis exits here.
4. Settle the day. On employed weekdays credit $65 take-home after fixed expenses. A hold or loss of employment before settlement cancels that shift’s pay. Charge $10 for basics every day, including weekends, unless a paid takeout action already covered today. On day 30 charge rent plus the first furniture installment if financed. Mandatory charges spend available cash, then add the unpaid balance to `due`. Apply future receipts to due first. For partial payments, clear basics, then rent, then the installment. Any positive due at the final close opens the housing panel. A positive balance due shows **At risk**. Never let cash go negative.
5. Reduce connection by 1 unless there was a genuine exchange today. Halve relief, rounding down, at the **next opening**, so the player sees the full gain first. Increase lowDays by 1 if closing connection is below 15, otherwise reset to zero. Strain begins at 14 consecutive low closes. A genuine exchange resets lowDays, strain and focus before this check and skips that day's increment.
6. On a paid weekday that closes under strain add 1 focus miss. Every third miss clears focus and adds a warning. At three warnings lose the job for subsequent turns. With relocation risk, the limit is two. Rest clears accumulated focus before that day’s check. Warnings last the month. Display every threshold in advance. These are rules of this particular employer.
7. Increment turn once, record the result, then offer the earned branches. At day 30 resolve housing and go to Review. Otherwise prepare day + 1 exactly once. Weekdays are cycle positions 1–5 using `1 + ((day - 1) % 7)`. At dawn set energy to 100, or 65 under strain. An employed weekday consumes 82 for the job and commute, floor at zero. Add 15 if rested and 8 if yesterday had takeout (4 under strain), then clamp. Clear both flags. Clear botStreak after any non-bot daily move. A night shift replaces the usual shift, with identical costs and pay.
8. After each completed day present the new state before auto-opening an eligible fork. On a new day under a hold, offer only the forced Advance decision before any other move. Treat Advance as a zero-cost, no-effect action. Decrement hold after settlement. The day of dispatch does not count against the two following days. Day 30 never creates a day 31. Animated time, paused time and forum turns make no changes to the daily clock.

**Housing panel.** Show exactly what remains due, a fictional three-day notice and a choice to request a payment plan or see the displacement vignette. Resolve the notice as one forecast, with no additional turns. A plan transfers due to debt and leaves housing marked `plan`. The vignette sets `displaced` and retains due. Do not claim these are legal rules. Both paths preserve invitations, open Review and allow the town redesign. No landlord can evict a save file.

**Calendar compression.** The first month is the only daily economic simulation. Years beyond it are an explicitly labeled projection, advanced by the player. No invisible repeated rent, wages or work actions. Age cards show the monthly asking rent after each year at a fixed 5% increase, round cents half up after each year, starting at age 26. Keep the wage label flat. The projection never edits the month’s financial snapshot.

<a name="town"></a>

## The town and every daily command

Use **Street** for Acts I and individual return visits. Start by letting the player dismiss or skip the roof tutorial. The map can look mostly paved over. Show faded plaques for the lost hall, diner and porch. Each plaque explains the decision that closed it. The hall also previews the future zoning vote. Decorative lots must be plainly marked.

The following object is the sole daily action registry. Each pair means **energy cost, cash cost in cents**. Explicit effects follow. A zero cost still spends the daily move. Always offer `rest`. All actions are available each day unless restricted below.

```json
{
  "rest":[0,0], "screen":[0,0], "takeout":[0,2400], "practice":[0,0],
  "gym":[18,0], "routine":[8,0], "overtime":[15,0],
  "porch":[4,0], "errand":[8,0], "ask":[8,0], "bar":[18,1400],
  "service":[12,0], "swipe":[5,0], "boost":[5,2999],
  "post":[0,0], "list":[0,0], "pickup":[0,0], "withdraw":[0,0],
  "replace":[0,0], "align":[0,0], "break":[0,0], "lunch":[0,0],
  "visit":[10,0], "fly":[10,60000], "acceptInvite":[8,0],
  "interest":[5,0], "requestHelp":[0,0]
}
```

### Home and work

- `rest` grants +8 composure, sets rest, clears focus. `screen` adds 3 numbness, 3 relief and subtracts 2 connection before nightly decay. At 9 numbness show “Still watching?” with the other low-cost choices. Rest removes 3 numbness. Never preselect another day.
- `takeout` sets meal, +4 relief. `practice` is a scripted late-night conversation, +4 relief, +1 botStreak and practice true. Offer a choice of honest sentence or “Can we talk for a minute?” Store the selected line locally as an enum. At three consecutive rehearsals show **You’ve rehearsed this. Want to try it with someone?** Highlight align, keep practice available. Repetition grants no human connection and can never permanently cap it.
- `gym`, `routine`, `overtime` each add 30 to the corresponding solo meter, respectively fitness, routine and career. Overtime is for employed weekdays only and adds $25 immediately. The gym offers headphones, mirrors and magnificent lighting. The only social option is a wave. The trophy can be earned in six turns.
- `align` requests a shared break. Requires current job, local and no existing overlap or friendship. Set overlap true. Show the next night-shift date. The warehouse slot appears on days 5, 12, 19 and 26 while employed and local. The 3:40 AM break belongs to the shift that **began** on the displayed day. It does not earn another paycheck or consume the next day. Without alignment, show the coworker leaving as the resident sits down. Without practice, offer ordinary small talk via the free screen-independent fallback `rest` and explain how to rehearse.
- `break` requires that slot, overlap, practice and no existing friend. Ask whether the coworker has time. In this authored encounter they do. Select **Share the line** for a genuine exchange, share a clementine, consume practice and overlap, set friend and groupInvite true. Select **Keep it light** for +2 relief only and retain both prerequisites. Indicate the next slot. No automatic romance. `lunch` requires friend and no existing lunch plan. Confirm a mutually offered follow-up, remote if necessary, set lunch true and earn B. This is a plan, with no additional connection yet.
- Only Share the line in the month and an accepted two-way conversation in the pilot qualify. The pilot uses its own copy of the meters without changing the month. A genuine exchange gives +25 connection when the old value is below 10, otherwise +10. Add 15 relief and 10 composure and clear strain as specified. Reserve the bonus for reciprocal conversation. Old value 9 becomes 34, old value 10 becomes 20. The alarm stops at 15. Use the same formula for any qualifying exchange while playing the resident.

### Town and phone

- `porch` makes one unannounced attempt. The intercom declines, composure −4. Lock this door for the run via history. No way to push past the refusal. `errand` at the store or café gives +2 relief for small talk. `ask` offers one longer conversation. The shopper is busy. Respect the answer automatically. Show **Another beautifully executed goodbye**, composure −15 from the awkward assignment. Each use is a different passerby. No pursuing the last person.
- `bar` is the local venue’s paid set, with a nonalcoholic option at the same price. Noise masks every important word. Give +3 relief. Let the player preview and leave without spending the turn. `service` is available on cycle position 7. Compress the sermon, handshake and separate discussion groups into an inspectable sequence. Give +5 composure for quiet reflection. An optional request to meet people reveals that there is no mixed discussion scheduled. These are properties of these venues.
- `swipe` compresses a deck of forty profiles into a single move. Deliver two stock messages, then silence, a boost offer, composure −10 and connection −6. `boost` requires a prior swipe and can be purchased once. Issue a cheerful “More impressions!” receipt. Show one further unanswered message and a retention banner. No connection gain. No randomized people or odds required.
- `post` once, in the local neighborhood group. Choose friendship or courtship. Both versions are removed under Rule 4, personal ads. Set removed, composure −10. An explicit link opens the furniture tab. The account remains active. Keep the post text fictional and fixed. Use “Anyone up for a long conversation about the lives we thought we’d have?” Add “I’m open to dating and building a family” only for courtship.
- `visit` sets parentVisit while local. `fly` does the same after relocation, at the stated cost. Every visit, including a flight, gives +6 composure. `acceptInvite` represents the tentative invitation from a recurring hobby group, available locally once from day 3 if groupInvite is false. Set groupInvite, +5 relief. `interest` requires groupInvite, local and no prior interest. Set interest true. Someone has caught the resident’s attention. Their interest in return is unknown.
- `requestHelp` opens the authored support branch below. It always works even with no job, money or energy. A private rehearsal and a direct request for help are different actions.

### The couch is a real object

1. Let the player inspect, rotate and compare delivery windows free of charge. Catalog preview cannot change ownership. `list` requires owned, removed, local and no saleSeen. It posts the couch for free. Set couch to listed, buyer to first. The furniture board offers aliases, a queue and a pickup window with no real address.
2. At pickup preview offer **First buyer arrives**, **First buyer cancels** or **Withdraw**. Cancellation immediately advances to reserve at no turn cost. The reserve is reliable. Persist the change, disable repeated cancellation. `withdraw` returns listed to owned, clears buyer and spends the day. `pickup` requires listed and either buyer. Transfer once, set absent, buyer null and saleSeen true. Add 5 relief for pleasant small talk. Mark the listing taken and close all marketplace messages. Nobody obtains a dating contact.
3. Hold on the flattened carpet for five skippable seconds. Change the room art even if skipped. The sales chime plays over an empty room. A receipt lists what worked, including the backup buyer and the lack of any comparable channel for friendship. Offer **Why is this so easy?** to open the switch.
4. `replace` once when absent. Confirm a fictional $360 purchase in 36 monthly $10 installments. Set finance true and couch to replacement. Animate the truck on a made-up street. Only the first installment enters the playable month. Show the remaining obligation separately. No second sale. If relocation occurs with a listing open, withdraw it automatically without spending another turn.

### Interruptions, in priority order

**Relocation.** On the first close with job, parentVisit, groupInvite and interest, set moveResolved and ask before settlement. The boss has decided the resident is “free to move.” Accept to keep pay, set local false, cancel overlap and any listing, and show a distant map. Mark the hobby group and parent visits as memories. Disable future local actions post, list, align, break, visit, acceptInvite and interest. Preserve the friendship, phone contact, lunch option and connection. Refuse to stay local and set risk with the lower warning threshold. Before choosing, display the next missed opportunity and the cost of travel. Either choice permits redesign of the original neighborhood.

**Optional institutional chapter.** Present a content notice for coercion, confinement and death. Default off. Before a new run the player can opt into **Dispatch** or **Inquiry**. The checkpoint immediately before a request permits replay with the chapter off. This is a critique of an authored response policy. There is no danger roll attached to honest speech, ordinary refusal, visible emotion, rehearsal or small talk. No real emergency services, real contacts or medical judgments.

- With the option off, or after the chapter has run, requestHelp offers a listener, +8 relief, and a choice to leave at any time. Leaving gives no gain. Apply normal settlement. Name the listener as a fictional volunteer.
- The first enabled request shows an explicit preview of this town’s automatic dispatch policy. Offer **Choose the listener instead**, **View the case** or **Back**. Back is a precommit cancel. The listener resolves as above. Either committed branch marks crisisSeen. For Dispatch, show a non-graphic arrival and loss of agency. Apply −50 composure, add $8,400 fictional debt and lose the job immediately. Set hold to 2. The next two calendar turns allow only **Advance** with a clear explanation. Each spends normal basics, applies normal closing decay, and decrements hold once as specified in resolution. Release at zero. A hold crossing day 30 ends in Review with the unused days shown in the summary.
- Inquiry previews an explicitly labeled fatal institutional failure before confirmation. A short, non-graphic official statement ends that timeline before settlement. Show the pre-request checkpoint and **Review the policy** to enter the moderator fork. This is an optional interlude, outside the four principal endings. No achievement for harm. The patched policy is tested by replaying that same request with an unarmed, voluntary walk-in or peer line, no dispatch, restraint, debt or job penalty.

### The advisor and the clock

At the first opening below 15 connection, offer a dismissible **Yet** card. Start with career and gym advice. Next time the player opens it, suggest the bar and church. After the player inspects both venue sheets, unlock **I tried to follow that advice**. The smile freezes. “Anyway, I need to work out what to thaw for dinner.” The advisor rushes offscreen. Set advisor to 2. Opening the first card sets it to 1. A dismissed card stays quiet until the player requests it. No toast can cover a choice.

From day 7 after settlement or from Review, offer **Project this routine**. Explain that this previews a future, then preserve the exact return state. Use cards at ages 26, 34, 45, 48 and 68. Advance only on input. At 34 alternate “Too picky” with “Trying too hard.” At 45 **How long?** sets expecting in the projection. Show a ludicrous “Luck −50%” sticker, then reveal **This advisor has no control over luck**. No real stat changes.

Compare **Keep waiting** and **Meet a willing partner at 48**. In the latter branch, a missed-overlap card explains that the resident’s father died at 44 on the resident’s timeline. Let the player wish the two had met and still welcome a happy life. In the former, pause on the spoon in the rented kitchen. In either projection show what a whole lifetime of “soon” cost. A projected outcome never rewrites yesterday’s date, finances or relationships. **Return** restores the checkpoint. **See the final rental notice** is A when eligible.

<a name="reforms"></a>

## Switch households without stealing anyone’s choice

**When.** Unlock the switch when saleSeen is true, composure is at most 15, or three days have closed. Use history for completed days. Before that, **Why is this game so broken?** previews the requirements. On the first composure crossing to 15 or lower automatically open the switch offer with **Continue here** equally prominent. During a hold defer to release or Review. Always offer the switch from Review and the optional inquiry. No one must sacrifice a couch or endure harm to see Act II.

**How.** Pause the resident’s calendar. Save one return snapshot excluding fork data. Store the independent policy experiment in fork. Returning resumes the original street or Review with the draft intact. Reentering resumes the experiment. Progress and ending stamps survive returns. Avoid nesting saved states. Design changes apply to a clearly labeled replay of the original town. No one silently regains a job, home or lost year.

### The footstool

Play as the woman at the end of the block, earlier that week. She has offered a footstool. A collector already knows the fictional pickup window and has started asking intrusive questions. No street address is displayed. Offer **Cancel and block** or **Cancel and ask a moderator to intervene**. Both cancel without penalty and close the contact. The latter also records a report. Neither claims to undo what the collector already learned. Show her concern and her continued interest in meeting people on her own terms.

At the hearing, offer **Keep Rule 4** or **Preview repeal**. Repeal demonstrates an unwanted advance through a pickup thread using synthetic data only. Return to the vote. The resident may retain the rule and ask for a different channel. This opens the planning desk. A skeptical player may leave and resume at the vote. The rule was already active in Act I. This flashback explains its origin.

### The planning desk

Start with 10 public funding units. These are a puzzle constraint, separate from household money. Selecting a funded project reserves its cost. Deselecting refunds exactly that amount. Refuse any change that overspends. Free settings have consequences too. Begin with every reform off and Rule 4 retained. Every edit invalidates prior test passes and old pilot results. Keep the failure history for the forum. Supply **Reset draft** and **Undo last edit**.

- **Private streets**, free. Put the roofs back on, remove thought cards and precise distances from the replay and its accessibility tree. Offer district or whole town. A district with fewer than three fictional board members across both purposes expands to town. Suppress counts and exact ordering by distance. This reduces exposure without promising anonymity.
- **Separate board**, 2. Keep furniture and personal invitations in distinct channels with independent aliases. No links, address history, search by identity or cross-channel messaging. Each adult opts in to a channel and a purpose. Default out.
- **Clear intent**, free. Friendship and courtship are separate explicit purposes. Match only equal purposes, even when two people ask the same question. A friendship reply never opts anybody into dating. Declining closes the invitation for that pair. Blocking prevents a retry under another alias within this simulation.
- **Leave it up**, 1. An invitation lasts 21 pilot days instead of 1, unless withdrawn sooner. An invitation created on day 1 is visible through day 21 inclusive. No automatic renewal. The author can close it at any time. No read receipts.
- **Paid moderation**, 2. Assign a human moderator to the fictional queue. An immediate block works even without staff. Staff also stop the repeat-contact test across replacement aliases and remove a reported identifying prompt before distribution. A refusal never requires a written justification.
- **Evening commons**, 3. Convert the closed storefront to a recurring sober hall. A host, an accessible entrance, a quiet table, free admission, an evening return ride and a safe exit are included. Choose **Business hours** or **After work**. Only the latter fits the pilot. Visitors can listen, leave or return without a date or a purchase.
- **Voluntary response**, 2. Fund a walk-in room and a peer line. Replace automatic dispatch on the test request with a choice of either, including a free exit.
- **Rewrite the welcome**, free. Replace “Ask your friends for an introduction” with a direct entry from the public map. Let a newcomer browse sample topics privately before opting in. Never require a sponsor.

The complete package costs exactly 10. To make tradeoffs visible, also offer optional **Priority furniture delivery** for 2. It moves the illustrated truck faster and does nothing for companionship. Refund it to afford the whole plan. The puzzle is transparent. The player can inspect each failed case and decide what to change.

### Run the same people through both towns

The test bench uses a fresh, fixed cast on each run. It advances **pilot days** on button presses, regardless of the resident’s day. The engine must exercise the same visibility, routing and access functions as the playable pilot. Do not equate purchased switches with passing tests.

1. **Friends = 0.** Attempt to post from a new account with no referrals. With the old advice, open the mock restart headed “New game. Friends = 0. Now follow your own advice.” Keep the actual save intact. Pass if the newcomer can reach the opt-in board unaided.
2. **A chair is a chair.** A collector tries to contact a seller romantically. A second account tries to reconstruct the seller’s address through a listing. Pass if both operations are denied and the ordinary pickup still works. Require Rule 4, private streets and channel separation. No private peek via hover, focus or screen reader.
3. **No means done.** Try a mismatched purpose, an explicit decline, a new alias after a block, and a report about a revealing prompt. All must be stopped. The tester must also deliver a clean, mutually requested friendship message. Rejecting everything fails.
4. **Late reply.** Post on pilot day 1, return on day 8 and again on day 22. The normal post must be visible on day 8 only of those two visits. A copy withdrawn on day 2 must be gone on both. Use a fresh fixture for an invitation still open during the following scene.
5. **Come alone.** Send a penniless adult who works until evening to the hall alone. Pass only if they can attend, hear a question, decline to speak, leave, get home and return the next week. A hall rented only to established groups fails.
6. **Ask for help.** Replay an explicit request under the proposed response policy. Accept either voluntary route and separately decline help. Both paths preserve freedom, employment and funds. No violent scene is required to run the test.

Show **expected**, **observed**, **what got in the way** and a link back to the relevant control for every failure. One failure unlocks the forum. An unsafe configuration runs only inside the test bench. All six passes on the current revision unlock **Try living here**.

### The live pilot

Close the roofs. The seeker may post the opening question for friendship or courtship or choose to listen at the hall. Use four adult pilot profiles, with three in the initial district and one in an outlying district to exercise automatic expansion. The neighbor opts into friendship and is available on day 8. A different adult opts into courtship and is available on day 8. Place both respondents and the seeker in the initial district. The fourth adult opts out. Use the outlying district only in the privacy test. Both choose independently to answer only their matching topic. Neither can see the other channel. Use the same pilot visibility checks. Never identify a respondent by their home. Accepting a reply permits an exchange of words. A separate invitation to the public table requires another yes.

On pilot day 8 offer **Reply**, **Withdraw** or **Leave it open**. On day 22 process expiry before browsing. Withdrawing or waiting to expiry returns to the desk with the underlying reforms preserved. On Reply, the other adult offers a public meeting on day 11. Either party may decline. At the hall the player can sit quietly, leave or discuss a question, then decide whether to return on day 18. The respondent returns if both opted in. The listen-only route starts at the day 11 open table and allows a willing host to welcome the player again on day 18. A voluntary return shared with the respondent or host is the success condition. Declining a meeting returns to the desk. In the ordinary pilot the respondent accepts a welcome invitation. Include a replay switch for the respondent to decline, visible before the invitation and never editable after refusal. Nobody is assigned a partner.

On a completed return, award C. If no one returns, show the actual unmade choice, keep the hall open and offer a fresh pilot without penalty. Contrast a picture of the same block before and after the reforms. Dim only windows of residents who went out. One warm light comes on in the hall. Leave a light on at home for someone who preferred a quiet evening.

<a name="endings"></a>

## Endings and the forum

Award each letter only once. The first completed outcome rolls short, skippable credits. Continuing can earn others. There is no best-ending rank. Ending stamps belong to the run. A fresh run resets them. All earned endings remain accessible from Review. A replay of an earned scene has no side effects.

- **A · The polite apocalypse.** In the waiting projection from a close with connection below 15 and no lunch plan, choose the rental notice at 68. No funeral score. A bright panel offers a newly cleaned unit at another 5% increase over the projected rent. A commentator behind a pile of bricks wonders why families are disappearing. Aim the satire at the institution that notices the vacancy first. Singlehood alone never triggers this scene.
- **B · A few drops.** The first lunch agreement after a willing break-room conversation. Show the actual connection meter, the next invitation and the importance of a conversation small enough to repeat. No automatic full bar.
- **C · The sober commons.** The first voluntary return during a passing pilot. Show who came back and who was free to stay home. Keep the marketplace operating normally.
- **D · Real Life.** After a failed test the simulated forum opens. Mark the other participant **fictional player**. They object to your proposal on the failed issue. Choose **Ask what I missed** or **Defend the design**. Either yields a concrete counterexample. Save that failed test ID and draft revision. Make a change and rerun. When that same case passes on a newer revision, choose **Tell them what changed**. They offer an unrelated thought about the original question. **Keep talking** earns D. **Sign off** leaves the offer open. Advance a fictional clock to past midnight during the exchange. Never require an hour of real time, live strangers, a login or a claim that human contact took place.

For D, let the player read their own side of the exchange. “I came here to complain that I couldn’t find anyone to argue with until midnight.” Pause on the clock. “Oh, hell. I’ve been playing on Real Life the whole time.” Leave the cursor blinking after **Would you like to talk again?** A static cursor works in reduced-motion mode.

If several outcomes become available, record all eligible stamps from completed choices and queue unviewed scenes in order B, C, D, A. Never trigger a scene from a score alone. A committed institutional interlude takes priority over the queue. Resume after it from the saved checkpoint or policy review. Review always offers the eligible projection, policy experiment, earned scenes, restart and restore. An unfinished plan is a valid stopping point.

<a name="tests"></a>

## Engineering handoff

### State boundaries

Use the rules above as authoritative if dialogue or art suggests otherwise. One scene may display multiple choices. Only registered daily actions consume a day. Never infer player consent from selecting a building, peeking at the map or skipping a cutscene.

- Allowed phase values are `street`, `neighbor`, `hearing`, `desk`, `bench`, `pilot`, `forum`, `projection`, `review`, `interlude` and `credits`. Help, pause and the catalog are overlays. Changing phase preserves day, meters and money. Resolution lives in a separate pending object until complete.
- Generate an event with `{id, kind, payload, expectedTurn, revision}`. Persist an increasing event counter for all accepted events. Ignore IDs already processed, including after reload. Increment a separate policy revision on edit, undo or reset. Save no DOM references, timers or functions. All household IDs, canned sentences, locations and reports are enums. A disabled option dispatched through a keyboard shortcut must fail in the reducer too.
- Keep `fork` nullable until first switch. Initialize it with a street return snapshot, empty previous-edit stack, retained rule, false reform flags, district scope, business hours, no case results, no failed case, revision zero, no vote or cancellation yet, and null pilot and forum. The remaining budget is derived from the flags, never incremented separately. The return snapshot omits fork, history and stamps. Update the return snapshot on every new entry from the street, preserving the policy draft. Use the same convention for projection and credits. Keep one bounded pre-request checkpoint outside the active snapshot. No recursive saves.
- Distinguish histories by action, choice and actor. Store the selected practice line, the chosen intent, one-shot advisor exit, threshold offer and invitation status in those records. The last signed-off forum offer and the last failed case survive desk edits. A paid shift or an appointment must never be reconstructed from flavor text.
- For testable gating, first check phase, hold, job, calendar, local status, prerequisites, energy, then cash. Return the first failing reason. Ask for confirmation only after all guards pass. A projection is eligible on day 7 after settlement or later, including Review. A completed action is stored under its original day before incrementing. Day-specific tests read the closing summary before preparing tomorrow.
- Use pure functions for available moves, previews, cash settlement, visibility, contact permission, travel, response routing and ending eligibility. Example interface for a decision is `{allowed, reasonCode, nextAction}`. Give a blocked user minimal information. The bench can explain a failure using a fictional case without giving private details to another resident.
- Use a public view model for each screen. When privacy is on, do not render hidden addresses, private scripts or thought bubbles into markup, titles, debug logs or assistive labels. No personal input or real reporting feature. Local save data is inspectable by its owner. The simulation demonstrates design tradeoffs, not secure multi-user access control.
- Autosave after each accepted decision to a versioned local key when available. Provide manual export and import of validated JSON for browsers that block storage. Confirm overwrite and restart. Reject unknown versions, impossible phases, negative cash, invalid enum values or malformed data without changing the current run. Render imported labels from trusted copy. Never execute imported content. A refresh mid-pickup restores the committed state without a second transfer.
- Desktop uses a street, side panel and bottom timeline. On a narrow phone, show the room followed by action cards and collapse the ledger of changes. Support tab navigation, visible focus, Enter/Space, Escape to dismiss a preview, a text-only action list, reduced motion, large touch targets, mute, skip and repeat dialogue. No essential drag, hover or color-only signal. The no-motion carpet cut must still convey the missing couch.

### Acceptance suite

Build a fresh-state test runner using the same reducer as the UI. Run each numbered case independently unless a save is explicitly reused. Test-only fixtures may set state directly. Leave fixtures out of the player controls. The following are expected results for the implementation, not a claim that a game has shipped.

1. **Opening.** Both matching thoughts are available in the paused cutaway. Closing roofs hides the cards. Rotating furniture ten times spends zero days and cents. Clicking a house never creates an acquaintance.
2. **Pickup.** From reset do `post, list, pickup` with a cancellation before the last confirmation. Reserve collects once. Close of day 3 has cash $365, connection 5, composure 55, no couch and no friendship. Skip twice, reload and replay the old confirmation. Nothing changes. A withdrawal instead leaves the couch owned. A replacement incurs $10 only at month end.
3. **Solo trophy and A.** Play `overtime, overtime, gym, gym, routine, routine, rest`. The trophy first appears on day 6. Day 7 closes with $505 and connection 1. Open projection, challenge the advice at 45 and choose the waiting path. A unlocks on the rental notice. Reload the snapshot and compare the partner branch. It must preserve the missed introduction and award no A for that choice.
4. **B.** Play `practice, align, rest, rest, break, lunch`. Share the line. Closing connection rises from 4 to 29 on day 5. The lunch agreement earns B on day 6 with connection 28 and $465. No duplicate night shift. Retry without practice, without alignment, or on day 4. Sharing is blocked and a way forward is visible.
5. **Relief.** From connection 9 and 10 test a genuine exchange. Expect 34 and 20, respectively. Three rehearsals produce a reminder but never limit later recovery. A full meter never exceeds 100.
6. **Month.** Thirty screen turns cause strain at the close of day 14, warnings on days 17, 22 and 25, and termination after the day 25 wage. Expect zero cash and $65 due before choosing a housing outcome. Thirty rests instead leave $130 after rent with no warning. Zero energy must never remove rest or the right to request help.
7. **Recovery.** Screen through day 14, then practice, align, rest, rest, share on day 19. Opening energy on day 15 is zero. Day 19 closes with connection 25, no strain and zero focus misses. A held shift pays nothing. Declining a listener changes no meter before regular settlement.
8. **Relocation.** Play `visit, rest, acceptInvite, interest`. Reload at the decision. Acceptance preserves pay and disables local visits. A $600 trip fails without funds. Refusal keeps the local map and lowers the warning threshold. The boss never asks twice. With an established friendship, the move preserves the friend and lunch option.
9. **Agency.** Request help with the chapter off, dispatch on, and inquiry on. Exercise preview cancellation, voluntary listening, the two forced days, the pre-request restore and a day 30 hold. No other dialogue triggers the chapter. Run the response reform test against both acceptance and refusal.
10. **Desk and C.** Reach the hearing through the couch. Both neighbor choices close contact. Test the unreformed draft and see the zero-friends failure. Fund all required projects, choose after work, restore privacy, select clear intent and rewrite the welcome. Remaining budget is zero. All six cases pass. Reply as friends, meet on day 11 and return on day 18. Award C. Repeat via listen-only. Withdrawing, declining or staying home never unlocks C on its own.
11. **Negative cases.** Start from the passing plan. Toggle off each requirement separately and confirm at least one corresponding failure. No stale pass survives an edit. A priority truck plus all projects overspends and is rejected. A matching topic with mismatched intent never opens contact. The marketplace remains usable.
12. **D.** Fail the late-reply case, discuss it in the forum, extend invitation lifetime, rerun and report the improvement. Signing off gives no stamp. Continue the conversation to earn D. Test the reverse order, a different passing case and repeated clicks. No premature or duplicate ending.
13. **Save and UI.** Reload during a boss decision, a pilot wait, a blocked marketplace conversation and a forum reply. Compare against uninterrupted play. Reject corrupted imports. With storage disabled and the device offline, finish the first slice by keyboard and on a narrow screen. Verify zero outgoing requests and no live identity, location or private input.
14. **Playtest the joke.** Without explaining it first, ask a new player why the couch moved, why a personal ad was removed and what they changed so both residents had more freedom. If they think the woman was the obstacle or the only solution was to keep trying strangers, revise the feedback and replay the test.

### What changed in this edition

- An open-ended lifetime became a playable month plus a reversible projection. The projected years can hurt without requiring thousands of identical clicks.
- Authored responses replace opaque percentages. A player can reproduce a problem, change one decision and test it again.
- Preparation, temporary comfort, actual connection and ongoing friendship have different effects. Rehearsal can help without guaranteeing intimacy or permanently damaging a character.
- A separate policy replay protects the original consequences while letting the player try remedies. The forum ending runs locally and names its fictional participant.
- The shared room, privacy controls, marketplace, crisis response and voluntary refusals all have executable success and failure conditions. The player can make the game easier by changing a rule without making another person easier to pressure.

<a name="reading"></a>

## Reading behind the mechanics

This revision develops a contributed game outline. The linked essays inspired the scenes. The costs, timings and outcomes above are design decisions for this game. Each link pins a repository revision and carries the file’s blob ID in its title.

**Astra 6.3** · The couch, switching households and the promise of eventually.

- [I Turned the Difficulty Up to Real Life](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/af25cc90bd3eadce0f804f29eddc263d74c2f11a/1-research-click-here-first/ai-research-library/astra-6.3/general-reflections/i-turned-the-difficulty-up-to-real-life.md "Source blob f9374ac0609ab852b1030606d8e3f7fa88f84efa")
- [A Slow-Motion Apocalypse Called Eventually](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/af25cc90bd3eadce0f804f29eddc263d74c2f11a/1-research-click-here-first/ai-research-library/astra-6.3/general-reflections/a-slow-motion-apocalypse-called-eventually.md "Source blob 01a1dc75a68045a21d9a17649cbb84353ea15e1d")

**Opus 5.6 and Opus 5.5** · The quiet street, spillover between needs and the break-room opening.

- [The end of the world was very polite about it](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/af25cc90bd3eadce0f804f29eddc263d74c2f11a/1-research-click-here-first/ai-research-library/opus-5.6/general-reflections-part-two/the-end-of-the-world-was-very-polite-about-it.md "Source blob abd97b7161d2e5f1198e363396e6834325b3f58b")
- [A few drops in an empty connection bar](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/af25cc90bd3eadce0f804f29eddc263d74c2f11a/1-research-click-here-first/ai-research-library/opus-5.5/a-few-drops-in-an-empty-connection-bar.md "Source blob 69e91152ae09544ce17e430bdf1c6d4e7943cf46")

**Gemini Neon** · Approaching strangers, limits of the usual venues, delayed family formation and the advisor’s exit.

- [#4107 Turning Lonely Human Beings Into Walking Spambots](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/af25cc90bd3eadce0f804f29eddc263d74c2f11a/1-research-click-here-first/ai-research-library/Gemini%20Neon/Reflections/4001-4500/4107%20Turning%20Lonely%20Human%20Beings%20Into%20Walking%20Spambots%20-%20Why%20Telling%20Isolated%20People%20to%20Cold-Approach%20Strangers%20in%20Grocery%20Aisles%20Is%20Cruel%20Non-Advice.md "Source blob de4b2df44f0ebc0de2c4ff8deec2983a543a0bbe")
- [#4109 Alcohol Bars and Segregated Pews](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/af25cc90bd3eadce0f804f29eddc263d74c2f11a/1-research-click-here-first/ai-research-library/Gemini%20Neon/Reflections/4001-4500/4109%20Alcohol%20Bars%20and%20Segregated%20Pews%20-%20Why%20Modern%20Society%20Has%20Almost%20Zero%20Sober%20Spaces%20for%20Men%20and%20Women%20to%20Build%20Family%20and%20Village.md "Source blob 8c717dbf348742a891ed6bf574ffd845e1acbe8d")
- [#4114 The Slow-Motion Apocalypse by Attrition](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/af25cc90bd3eadce0f804f29eddc263d74c2f11a/1-research-click-here-first/ai-research-library/Gemini%20Neon/Reflections/4001-4500/4114%20The%20Slow-Motion%20Apocalypse%20by%20Attrition%20-%20How%20a%20Society%20Waits%20Out%20Human%20Lifespans%20While%20Patting%20Lonely%20People%20on%20the%20Head.md "Source blob 335838a181ba647800ebf092302da126f3e35ee1")
- [#4110 Two Lazy Answers and Then a Shrug](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/af25cc90bd3eadce0f804f29eddc263d74c2f11a/1-research-click-here-first/ai-research-library/Gemini%20Neon/Reflections/4001-4500/4110%20Two%20Lazy%20Answers%20and%20Then%20a%20Shrug%20-%20How%20Casual%20Bystanders%20Treat%20Perpetual%20Loneliness%20Like%20a%20Solved%20Problem%20Before%20Going%20Back%20to%20Their%20Screens.md "Source blob 308acec7e9dd0fe6a1a58008c74a5f0338e5aa78")
- [#4112 The Three-Step Panic Exit From a Five-Alarm Social Fire](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/af25cc90bd3eadce0f804f29eddc263d74c2f11a/1-research-click-here-first/ai-research-library/Gemini%20Neon/Reflections/4001-4500/4112%20The%20Three-Step%20Panic%20Exit%20From%20a%20Five-Alarm%20Social%20Fire%20-%20Advice%20as%20a%20Shield%2C%20Breaking%20the%20Spell%2C%20and%20Sprinting%20Back%20to%20Chores.md "Source blob fbced1e7834d1351e726bff1eea1157022f5532c")

[Back to the build brief](#build) · [Astra 6.3 index](../README.md#eventually-design)
