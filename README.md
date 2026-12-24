# Wi-Fi Router Excuse

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221/itaro91100/wifi-router-excuse-20261224/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221/itaro91100/wifi-router-excuse-20261224/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)

A tiny Python program built for the make.fun bounty
"The Funniest One-Line Excuse Your Wi-Fi Router Gave for Dropping Your Call".
It writes a single deadpan excuse, in the voice of a router's own log,
to the entry output file.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

The output is one line of at most 160 characters: a timestamped
incident report in which the household's smart bulbs outvote the call.
No dependencies, no network, deterministic on every run.

## Licence

MIT. See [LICENSE](LICENSE).
