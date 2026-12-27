# Candidates — Monday Ate My Alarm

Skill: copywriter (25 headlines, winners hide in 15-25, clarity over
cleverness, 5-pass edit, cut filler) + eval-frameworks (rubric grader
sliced by category, never aggregate-only; head-to-head gate).
Both SKILL.md read in full before building.

Judge criteria (RULES.txt, in order): C1 funny one-line excuse for a
Monday morning disaster (hard filter); C2 laugh on first read via
surprise turn, not strained pun; C3 specific and lived-in, not generic
late-for-work; C4 whole joke in one breath, no warm-up; C5 natural
said aloud, crisp textable wording. Best lines make a small disaster
enormous and entirely the alarm clock's fault.

## Analysis 1 — criteria / judge
C1 is a hard filter: name Monday + alarm + lateness in the line itself,
or lose to any line that does. C2/C3 decide among passers: one surprise
turn saved for the final words, one concrete lived detail (coffee,
keys, blinking 12:00). C4/C5 punish tails after the punch and
slogan-shaped cleverness. Length alone scores nothing; tie-break goes
to fewer bytes, so economy is free upside.

## Analysis 2 — differentiation
Field floods: "alarm didn't go off", snooze-button puns, dog/cat ate
it, traffic, "Monday hates me", generic sorry-I'm-late. Avoid all as
the mechanism. Fresh mechanisms: dream-self covering the shift, alarms
bribed by the weekend, alarm resigning/unionizing, role-reversal
snooze, power-cut 12:00 blink, both parties assuming the other handled
Monday. Winner must blame the alarm while sounding like a real text.

## Analysis 3 — weaknesses to iterate
Risk: dream premise without "Monday"/"late" fails C1; fix by framing
"Sorry I'm late: Monday's alarm..." Risk: two clauses diluting punch;
fix by ending on the punch ("left real me asleep") with nothing after.
Risk: clever-over-clear; every finalist read aloud, stock phrases cut.

## 25 candidates
1. My alarm snoozed itself, then filed for overtime — I woke up as its replacement.
2. Alarm went off, I negotiated, Monday won on penalties.
3. My alarm didn't fail; it promoted itself to weekend and left me covering Monday.
4. Sorry, my alarm clock unionized overnight and Monday is now a picket line in my bedroom.
5. My alarm whispered "snooze" like a coworker covering for me, then told Monday where I live.
6. I set three alarms; Monday bribed all three with the weekend.
7. My alarm went off in my dream, so dream-me got up, made coffee, and left real me asleep.
8. Alarm rang, I slapped snooze, and Monday used those nine minutes to hide my keys in the fridge.
9. My phone alarm died at 1%, so Monday walked in unannounced and ate my keys, shirt, and dignity.
10. Sorry I'm late: my alarm clock saw Monday coming and played dead so well I copied it.
11. I woke up to my alarm apologizing — apparently it had been snoozing me since Friday.
12. My alarm clock and Monday are in a relationship now; I found out when neither woke me.
13. Set alarm for 6, woke at 9 to it blinking 12:00 like it had seen things and chosen silence.
14. My alarm did ring — in the other room, muffled by the laundry I swore I'd fold Sunday.
15. Monday ate my alarm, spat out my keys, and left me negotiating with a bus that doesn't negotiate.
16. Sorry, I outsourced waking up to a clock that thinks Monday is a rumor.
17. I hit snooze once and Monday moved into my flat, changed the locks, and hid one shoe.
18. My alarm clock retired mid-ring; I'm now its pension plan and I'm late.
19. Alarm: 6am. Me: up. Reality: that was a dream with excellent sound design.
20. My cat sat on my alarm, Monday sat on me, and somehow I'm the one apologizing.
21. I set my alarm to "weekday" — it interpreted Monday as a suggestion and Friday as a lifestyle.
22. Sorry, my alarm rang so quietly Monday thought it was a secret and kept it.
23. Monday didn't beat my alarm; it unplugged it, wore its face, and blinked 12:00 at me.
24. I woke up late because my alarm and I both thought the other one was handling Monday.
25. Sorry — my alarm clock hit snooze on me, then charged me nine minutes per press.

## Rubric slices (top 6, C1-C5, 0-2 each, sliced not aggregate)
- #7 dream-me: C1 1 (no Monday/late yet) C2 2 C3 2 C4 2 C5 2
- #6 bribed alarms: C1 2 C2 2 C3 1 C4 2 C5 2
- #24 both assumed: C1 2 C2 1 C3 1 C4 2 C5 2
- #13 blinking 12:00: C1 1 (no Monday) C2 2 C3 2 C4 1 C5 1
- #25 snooze on me: C1 1 (no Monday) C2 2 C3 1 C4 2 C5 2
- #3 promoted to weekend: C1 2 C2 1 C3 1 C4 2 C5 1

## Head-to-head gate (first differing criterion decides)
- #7 vs #6: C1 #6 ahead pre-fix; after C1 fix (below) tie, C2 #7
  wins — dream-self doing the morning is a bigger surprise turn than
  bribery, and coffee detail wins C3 too. #6 is runner-up.
- #7 vs #24: C2 #7 (dream-me acts) beats mutual-assumption shrug.
- #7 vs #13: C4/C5 #7 crisper; #13 tail "chosen silence" lingers.
- #7 vs #25: C3 #7 coffee/dream specificity beats abstract reversal.

## 5-pass edit on #7 (copywriter)
1 Structure: excuse frame -> dream alarm -> dream-me acts -> punch.
2 Cuts: "went off" -> "rang"; dropped second "got up" clause weight.
3 Clarity: added "Sorry I'm late: Monday's" so C1 is explicit.
4 Voice (aloud): "dream-me / real me" parallel reads like a real text.
5 Power: punch moved to final words, nothing after "asleep."

## Winner (97 chars, one line)
Sorry I'm late: Monday's alarm rang in my dream, so dream-me made coffee and left real me asleep.

Runner-up: #6 "I set three alarms; Monday bribed all three with the weekend."
(lost C2/C3: neat but no lived detail, bribery is a stock mechanism.)

## 3x file review
1 Compliance: main.py at root writes /output/entry.txt, 97-char single
  line, gate 1-160 UTF-8 non-whitespace PASS, no secrets/network.
2 Entrypoint: hand-written in builder session, genuine second editing
  pass (checked_line gate validation added after first run), re-run
  python3 -P -s main.py PASS.
3 Package: README 3 live make.fun badges + bounty links, no
  placeholders; LICENSE MIT; CANDIDATES.md present.
