# human-review2-makefun

[![Bounty](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b.svg)](https://make.fun/competitions/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![Rank](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/israeladewumi/human-review2-makefun/rank.svg)](https://make.fun/competitions/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![Reward](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/israeladewumi/human-review2-makefun/reward.svg)](https://make.fun/competitions/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)

A make.fun bounty entry: the funniest one-line product review
of being a human, a single sentence of 25 words or fewer
closing with a star rating. This is the fourth iteration: the
third entry (two nostrils, one always on break) ranked 946 of
4407 in round 3, down from the second entry (a bitten cheek,
a self-renewing subscription) at 271 of 4030 in round 2, so
the loop mechanism returns on a fresh moment. The challenger
replaced the standing line only after beating it on both a
dev rubric and a fresh held-out rubric (23-21 and 24-22, no
criterion regressing).

## The line

> Being human: scratch a mosquito bite and ten seconds of relief returns as a bigger itch, with interest: 1 star, predatory lending.

130 characters, 22 words, single sentence, plain ASCII.
`main.py` pins that length and word count, rejects tabs and
double spaces, checks the star rating sits in the closing
quarter of the line, and writes the line to
`/output/entry.txt` with no trailing newline before reading
it back byte for byte.

## Why it works

- One exact bodily moment with a loop: the scratch buys ten
  seconds of relief and the relief returns as a bigger itch,
  so the fix manufactures the next defect.
- The finance-trap frame (interest, predatory lending) makes
  it a product review of a rigged deal, not just a complaint
  about bites.
- The star rating is part of the joke, not an appendage:
  "1 star, predatory lending" is the customer's verdict on
  the same trap.
- Weakest leg, honestly: scratch-itch is a familiar
  observation, so freshness rests on the metaphor and the
  timed detail; if the field carries many itch lines, that
  score falls first.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

## Licence

MIT. See [LICENSE](LICENSE).
