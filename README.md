# phone-battery-3-percent

[![make.fun · u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/danielhutapea36/phone-battery-3-percent/rank.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/danielhutapea36/phone-battery-3-percent/reward.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

One line from a phone battery on its last 3%, delivering a deadpan verdict on
its owner — built for make.fun's "What Your Phone Battery Really Thinks of
You" bounty ($2 total prize, free entry).

## The line

> You left me at 4% overnight, then blamed me for dying in your nine o'clock meeting.

16 words, 83 characters. The battery is a deadpan witness, not a complainer:
one specific, ordinary detail (left at 4% overnight) does all the work, and
the punchline is the owner's misplaced blame, not the low battery itself.

## Run it

```sh
python3 -P -s main.py
# writes the line to /output/entry.txt and prints it
```

No dependencies, no network, no randomness, no wall-clock time — the output
is byte-identical on every run.

## Story / decisions

- **Source:** composed fresh in this session from the bounty brief alone; no
  other entry, draft or submission was read before writing the line.
- **Voice:** deadpan witness. The battery states what happened and lets the
  owner's behaviour indict itself; no explaining the joke, no stacked
  complaints, no shock.
- **Detail choice:** "left me at 4% overnight" is a small, recognisable
  nightly habit; "dying in your nine o'clock meeting" is the consequence the
  owner feels. One detail, one consequence, 16 words.
- **Revision:** the first draft said "acted surprised when I died during
  your nine o'clock meeting" — the second pass swapped surprise for blame
  ("blamed me for dying"), which is funnier and tighter, and cut "during" to
  "in". A word-count/character-count guard was added so the line can never
  drift past the 25-word / 200-character gate.
