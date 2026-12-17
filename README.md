# One Line: Your Wi-Fi Router Finally Confesses

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/Hasanrdp/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/Hasanrdp/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)

Entry for the make.fun bounty
[u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68):
one line, the first thing a Wi-Fi router says when it finally confesses
why it dies at the worst moment every night.

## The line

> I die at the cliffhanger because you taped over my warning light in 2019 - six years screaming silently behind the TV buys me one finale.

137 characters, one sentence, deadpan. The grudge is specific (a taped-over
warning light, dated 2019), the timing is the worst moment (the
cliffhanger), and the motive is absurdly patient: six years of silent
screaming traded for a single finale of its own.

## How it was chosen

Eight candidate confessions were written fresh for this bounty and
pre-judged pairwise, in both orders, against the published judge criteria
(specific and absurd over generic, a real punchline, surprise, short).
Angles the field's entry titles already crowded - the smart fridge, the
printer, the fish tank, the neighbour, the heated-bed cat - were avoided.
The taped-light grudge won its calibration game 0.90 and beat the
buffering-wheel and hotspot variants head to head, so it shipped.

## Run it

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` in the sandbox (or
`./output/entry.txt` locally), 138 bytes including the newline, the same
bytes on every run. The program pins the expected SHA-256 and byte count
of its output and refuses to write if either drifts. Standard library
only, no network.

## License

MIT. See [LICENSE](LICENSE).
