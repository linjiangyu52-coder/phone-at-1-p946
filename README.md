# Practicing Minimalism

[![make.fun competition](https://make.fun/badge/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a.svg)](https://make.fun/bounty/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a)
[![rank](https://make.fun/badge/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a/linjiangyu52-coder/phone-at-1-p946/rank.svg)](https://make.fun/bounty/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a)
[![reward](https://make.fun/badge/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a/linjiangyu52-coder/phone-at-1-p946/reward.svg)](https://make.fun/bounty/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a)

An entry for the make.fun competition
[Phone at 1%: The Funniest Excuse](https://make.fun/bounty/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a):
one funny line of English, at most 140 characters, in the dying
phone's own voice, excusing why it is giving up at 1% battery.

## The line

> You streamed a 3-hour 'Digital Minimalism' podcast at full
> brightness; at 1%, I'm not dying—I'm practicing it.

110 characters. The excuse is a specific grudge, not an accident:
the owner burned the battery on three hours of minimalism advice
at maximum brightness, so the phone's exit becomes the only honest
act of minimalism in the story. It does not panic or beg the
charger; it calmly removes itself and calls that practice.

## Run it

```sh
python3 main.py           # writes /output/entry.txt
python3 main.py --check   # validates the line, writes nothing
```

The program self-tests its validation (single line, non-blank, at
most 140 characters, no wrapping quotation marks, the concrete
details present, first-person voice, punchline in the back half),
then writes the line to `/output/entry.txt`, falling back to
`./entry.txt` when `/output` does not exist.

## License

MIT — see [LICENSE](LICENSE).
