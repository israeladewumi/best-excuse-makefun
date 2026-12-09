# Grade — Best Excuse Wins (u-cukimbekk-best-excuse-wins-ff0b70e9)

Gate: `/output/entry.txt` is UTF-8 text of 1–140 characters, not only
white space; the brief asks for one single-sentence excuse for missing
a deadline. Judge criteria, in order: (1) stays on subject, (2) sounds
like a real excuse said out loud, specific voice and detail, (3) laugh
from surprise, understatement or a sharp turn, not stock or pun,
(4) lands on first reading, (5) tight, every word carrying weight.
Each criterion scored 0–5, total /25.

## Candidates

| # | Line | Chars | C1 | C2 | C3 | C4 | C5 | /25 |
|---|------|------:|---:|---:|---:|---:|---:|----:|
| C1 | Sorry, I set my reminder for the deadline itself, so it reminded me exactly when it was too late. | 97 | 5 | 5 | 4 | 5 | 4 | 23 |
| C2 | Sorry, I finished it at 11:58 but spent 12 minutes deciding whether 'Best,' sounded too desperate. | 98 | 5 | 5 | 5 | 5 | 4 | 24 |
| C3 | My calendar said Thursday, I believed it, and Thursday was yesterday. | 69 | 4 | 4 | 4 | 4 | 5 | 21 |
| C4 | I had it done, then I proofread it once and talked myself out of every sentence. | 80 | 5 | 5 | 4 | 5 | 4 | 23 |
| C5 | I opened the file to send it, saw one typo in the filename, and lost the next hour to shame. | 92 | 5 | 4 | 4 | 4 | 4 | 21 |
| C6 | I was waiting for it to feel finished, and it never did, so now it's late and still unfinished. | 95 | 5 | 5 | 3 | 5 | 4 | 22 |
| C7 | I put 'send by 5' in my notes app, which is where good intentions go to be beautifully formatted. | 97 | 4 | 4 | 4 | 3 | 3 | 18 |
| C8 | I met the deadline in my head three times, which apparently doesn't count. | 74 | 5 | 4 | 4 | 5 | 5 | 23 |
| C9 | I left it till I was 'in the zone' and the zone had the day off. | 64 | 4 | 3 | 3 | 4 | 4 | 18 |
| C2a | I finished it at 11:58 but spent 12 minutes deciding whether 'Best,' sounded too desperate. | 91 | 5 | 4 | 5 | 5 | 5 | 24 |

Notes on scoring:

- C2 vs C2a tie at 24, but the judge goes through the criteria in
  order and lets the first difference decide unless a later one
  differs by much more. C2 wins criterion 2 (the apology makes it
  sound like an excuse a person would actually send, which matters
  because the winner becomes the sponsor's standing excuse); C2a's
  one-point tightness edge on criterion 5 is not "much more", so C2
  stands.
- C8 is the runner-up on tightness, but it reads as an aphorism
  rather than a sent excuse: no concrete detail, so criterion 2
  drops to 4 and C2 takes the head-to-head at the first differing
  criterion.
- C1 and C4 are strong, sayable self-owns, but their turns are
  broader; C2's quoted 'Best,' is the most specific detail in the
  set and the sharpest turn (done early, late anyway).
- C9 leans on a stock phrase shape ("in the zone"), which criterion
  3 penalises; C7 needs a second beat to land, costing criterion 4.

## Foils

| Foil | Line | C1 | C2 | C3 | C4 | C5 | /25 |
|------|------|---:|---:|---:|---:|---:|----:|
| F1 stock | Sorry, my dog ate my laptop, so I couldn't finish it in time. | 5 | 2 | 1 | 5 | 3 | 16 |
| F2 obvious pun | Sorry, I missed the deadline because time flies, and I forgot to wing it. | 5 | 2 | 2 | 4 | 4 | 17 |
| F3 generic shrug | Sorry, things came up and I just couldn't get it done in time. | 5 | 1 | 1 | 5 | 3 | 15 |

## Head-to-heads: C2 vs each foil, both orders

Margins use the judge's 1 (by a hair) to 5 (overwhelmingly better)
scale. Each pair was judged in both label orders; the verdict
followed the text, not the label.

### C2 vs F1 (stock)

- Order A=C2, B=F1 → **A wins, margin 4.** Both stay on subject.
  First difference is criterion 2: C2 has a specific, sayable voice
  (11:58, 12 minutes, 'Best,'); F1 is the stock dog-ate-it shape
  with the noun swapped. Criterion 3 widens it: C2's turn is a
  surprise, F1 is exactly the stock phrase the brief says falls
  away early.
- Order A=F1, B=C2 → **B wins, margin 4.** Same reasoning with
  labels reversed; no label advantage.

### C2 vs F2 (obvious pun)

- Order A=C2, B=F2 → **A wins, margin 4.** First difference is
  criterion 2: C2 sounds like something a colleague would actually
  send; F2 sounds written for the joke. Criterion 3 confirms it:
  the brief scores an obvious pun below surprise or understatement,
  and "time flies / wing it" is the pun doing all the work.
- Order A=F2, B=C2 → **B wins, margin 4.** Same reasoning with
  labels reversed.

### C2 vs F3 (generic shrug)

- Order A=C2, B=F3 → **A wins, margin 5.** F3 is the brief's own
  failure example on criterion 2 ("rather than a generic shrug")
  and earns no laugh on criterion 3; C2 differs hugely on both,
  which is what margin 5 is for.
- Order A=F3, B=C2 → **B wins, margin 5.** Same reasoning with
  labels reversed.

C2 beats all three foils in both orders, with no verdict flipping
on label order.

## Final entry

> Sorry, I finished it at 11:58 but spent 12 minutes deciding whether 'Best,' sounded too desperate.

- Characters: 98 (gate 1–140), UTF-8, single sentence, one line,
  no padding white space, no trailing newline.
- Bytes: 98. SHA-256 of `/output/entry.txt`:
  `8df81fd1509aef724b27eed6046c29a33e715e69755ebbe0870acf2fbd3dd04f`
- Mock-run twice locally: both runs exit 0, stdout identical,
  output files byte-identical (`cmp` clean), SHA-256 identical
  across runs. `main.py` validates the gate in code (single
  sentence/line, 1–140 chars, no padding, UTF-8) before writing;
  deterministic, stdlib only, no clock, randomness or network.
- Rubric score: **24/25**.

## Weakest leg

Criterion 5 / first-reading maths. The line never says the word
"deadline": the miss is inferred from 11:58 plus 12 minutes
crossing midnight, and the 'Best,' detail assumes an email-shaped
deadline. A reader who does not do the clock maths, or whose
deadline was not an email, gets a slightly softer laugh — that is
why criterion 5 scores 4, not 5 ("Sorry" and "it" also spend seven
characters on voice rather than joke). The trade was kept
deliberately: criterion 2 outranks criterion 5 in the judge's
order, the apology and the sign-off detail are what make it sound
like a real sent excuse, and 11:58 → 12:10 lands fast for most
readers. Residual field risk: with ~3,222 submissions, other
entries will also mine overthinking and email anxiety; the quoted
'Best,' and the exact two-minutes-early clock are the
differentiators, and they are also the part most exposed if a
near-identical line is already in the field.
