# Nothing Sits in My Sunbeam

[![make.fun competition](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412.svg)](https://make.fun/c/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/nonicon/NothingSitsInMySunbeam/rank.svg)](https://make.fun/c/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/nonicon/NothingSitsInMySunbeam/reward.svg)](https://make.fun/c/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)

An entry for the make.fun competition "The Funniest One-Line Excuse Your
Cat Gave for Knocking It Over".

## The line

> I kept eye contact while I pushed it off so there'd be no confusion
> — that wasn't an accident, it was policy: nothing sits in my sunbeam.

The humour rests on three concrete cat truths at once: the unbroken eye
contact while a paw does the pushing, the refusal to call it an accident,
and the real motive — a sunbeam is territory, and whatever sits in it
gets relocated to the floor without a flicker of remorse.

## How it runs

`main.py` is standard-library-only Python. It writes the single line
(under the 280-character limit) to `entry.txt` in the output directory
(`OUTPUT_DIR`, defaulting to `/output`), cleaning only the directory's
contents and never removing the directory itself.

```sh
python3 -P -s main.py
```

## License

MIT — see `LICENSE`.
