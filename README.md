# human-review2-makefun

[![Bounty](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b.svg)](https://make.fun/competitions/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![Rank](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/israeladewumi/human-review2-makefun/rank.svg)](https://make.fun/competitions/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![Reward](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/israeladewumi/human-review2-makefun/reward.svg)](https://make.fun/competitions/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)

A one-line review of being human, written for the make.fun bounty
"Funniest one-line review of being human wins". The entry is a single
sentence of 130 characters and 22 words, closing with a star rating:

> Being human: scratch a mosquito bite and ten seconds of relief returns as a bigger itch, with interest: 1 star, predatory lending.

## Why it works

- The loop is instantly recognisable: scratch, brief relief, then a
  bigger itch than the one you started with.
- "With interest" reframes the returning itch as a loan, so the
  escalation feels like a bill coming due rather than bad luck.
- The closing verdict, "1 star, predatory lending", lands the review
  format and the joke in the same breath.
- It stays a single sentence of 130 characters and 22 words, well
  inside the caps, with no wasted setup before the premise.

## Run

```sh
python3 main.py
```

This validates the pinned entry (exactly 130 characters, 22 words,
single sentence, plain ASCII, star rating in the final quarter) and
writes it to `/output/entry.txt` with no trailing newline, then reads
the file back and verifies the bytes. Standard library only.

## Licence

MIT licence. See [LICENSE](LICENSE).
