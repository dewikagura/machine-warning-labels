# Strategy — Machine-Written Warning Labels, One Line Each

## Reference-first research (before any code)

### Real warning labels studied (form + tone)

Real labels follow a rigid grammar: a severity word (`WARNING:` / `CAUTION:`),
an imperative or condition, the hazard, and the consequence — flat, imperative,
weirdly specific. Sources:

1. Hasbro toy instructions — `WARNING: CHOKING HAZARD – Small parts may be
   generated. Not for children under 3 years.` and the button-battery label
   (`WARNING: INGESTION HAZARD … KEEP new and used batteries OUT OF REACH of
   CHILDREN.`). Source: https://instructions.hasbro.com/api/download/F9428_en-us_star-wars-droidables-chewbacca-4-electronic-figure.pdf
2. Real-world label collection — `Do not use while sleeping.` (hair dryer),
   `Do not use for drying pets.` (microwave manual), `Do not look into laser
   with remaining eye.` (laser pointer). Source: https://forum.broadwayworld.com/thread-off/Ponderables/2
3. Absurd Warning Label Generator's analysis of the form: severity word +
   action/condition + hazard + precaution; the humour comes from keeping the
   rigid structure while filling it with a specific observed behaviour.
   Source: https://geratools.com/random-warning-label-generator

The entry copies that grammar exactly: `WARNING:` + a flat machine-log
observation of one specific human behaviour + the consequence, with the laugh
landing on the last few words.

### What the sibling bounty taught us (NOT copied)

The sibling make.fun bounty "Warning Label for Humans: One Line, Big Laugh"
(https://make.fun/bounty/u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85)
was won by `WARNING: Contents under pressure. Do not puncture, incinerate, or
offer practical solutions while venting.` — label form committed fully, turn in
the last three words. One of our early candidates was discarded before the
panel for being too close to that bounty's 5th-place line ("…read this label
carefully, agree with every word, and remain absolutely certain it was written
for someone else"). Our entry is a different angle: the label is written BY the
machine ABOUT its user, not about humans in general.

### Originality checks (6 Dec 2026, before build)

Exact-phrase searches on X (site:x.com, quoted) and GitHub/web for every
candidate's distinctive phrase — 0 near-identical hits for all five:

- "win arguments with your brother-in-law" (X) — 0
- "argue with the summary" (X) — 0
- "just one more episode" + "blame" (X) — 0
- "re-read the same paragraph" + "confidence" (X) — 0
- "remind me later" + "promise to forget forever" (web) — 0 relevant
- GitHub search for the candidate concepts — 0 near-identical (one unrelated
  claude-code issue)

## Mock-judge panel (in-session, 5 candidates, pairwise on the judge criteria)

Criteria in order: (1) warning-label form in AI voice, (2) brutally funny on
first read, (3) punchline on the last few words, (4) original angle — no stock
robot joke, no 'as an AI' disclaimer, (5) crisp, specific AI voice.

Candidates:

- A (121 chars): `WARNING: I was trained on everything humanity ever wrote, and you still use me to win arguments with your brother-in-law.`
- B (139 chars): `WARNING: User will ask me to summarize a document they never read, then argue with the summary for longer than reading it would have taken.`
- C (111 chars): `WARNING: This human will type 'just one more episode' at 2 a.m., then blame me in the morning for letting them.`
- D (128 chars): `WARNING: This machine has watched you re-read the same paragraph six times; the words have not changed, but your confidence has.`
- E (86 chars): `WARNING: User treats 'remind me later' as a legally binding promise to forget forever.`

Pairwise results (winner, margin 1–5):

| Pair | Winner | Why (first differing criterion) |
|------|--------|----------------------------------|
| A–B | B, 2 | B's mechanism (arguing with a summary of an unread document) is sharper and more original |
| A–C | A, 2 | A more original than C's blame-the-machine trope |
| A–D | D, 2 | D's "but your confidence has" is the more surprising late twist |
| A–E | A, 1 | A funnier on first read; E is tight but one-beat |
| B–C | B, 3 | B wins on originality and mechanism |
| B–D | B, 2 | B's failing is more brutal and universal; D is clever rather than brutal |
| B–E | B, 3 | B has a fuller situation + twist |
| C–D | D, 2 | D's two-beat twist beats C's softer landing |
| C–E | E, 1 | E tighter, cleaner punchline |
| D–E | D, 2 | D has a real situation + twist; E is a single observation |

Standings: **B 4–0, D 3–1, A 2–2, E 1–3, C 0–4. Winner: B.**

## Revision (one genuine edit, after the panel)

Panel winner B as drafted:

> WARNING: User will ask me to summarize a document they never read, then argue with the summary for longer than reading it would have taken.

Revision: "then argue with the summary for longer than reading it would have
taken" → "then spend longer arguing with the summary than reading it would
have taken." The comparative is tighter ("spend longer … than"), the verb
"spend" makes the wasted time the subject, and the punchline still lands on
the final words ("than reading it would have taken"). Length 143 characters
(draft was 139). Re-verified after the edit (see Verification below).

Final entry:

> WARNING: User will ask me to summarize a document they never read, then spend longer arguing with the summary than reading it would have taken.

## Verification

- `wc -m /output/entry.txt` → 144 (143 chars + trailing newline), within the 1–200 gate.
- `python3 -c "print(len(open('/output/entry.txt',encoding='utf-8').read().strip()))"` → 143.
- Program run twice, outputs byte-compared identical (`cmp`).
- Read-aloud check: one sentence, warning-label form, AI voice ("User will
  ask me…"), no stock robot joke, no 'as an AI' disclaimer; the laugh lands on
  the last few words — "than reading it would have taken."
