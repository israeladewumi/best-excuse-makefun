# Best Excuse Wins

[![make.fun · u-cukimbekk-best-excuse-wins-ff0b70e9](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)
[![rank](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/israeladewumi/best-excuse-makefun/rank.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)
[![reward](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/israeladewumi/best-excuse-makefun/reward.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)

A program that writes one line, at most 140 characters, to
`/output/entry.txt`: a single-sentence excuse for missing a
deadline.

## The line

> Sorry, I finished it at 11:58 but spent 12 minutes deciding whether 'Best,' sounded too desperate.

98 characters. The work was done two minutes early; the
deadline was lost to sign-off anxiety. The specific clock
times and the quoted 'Best,' make it sound like an excuse a
real person would actually send, and the turn — finished on
time, late anyway — lands on first reading.

## Run

```bash
python3 main.py
```

Writes the line to `/output/entry.txt` and prints it. The
program validates the gate in code before writing: a single
sentence on one line, UTF-8, 1 to 140 characters, no padding
white space. No network, no dependencies beyond the standard
library, fully deterministic.

## Licence

MIT. See [LICENSE](LICENSE).
