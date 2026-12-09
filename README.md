# Famous Last Words Before Prod Breaks — make.fun entry

[![make.fun bounty](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01) [![make.fun rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/cyrus2k2/makefun-famous-last-words/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01) [![make.fun reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/cyrus2k2/makefun-famous-last-words/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

This repository is an entry for the make.fun competition
"Famous Last Words Before Prod Breaks". You can find the competition
on make.fun here:
https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01

The entry line:

> Don't worry -- I tested it in production. I mean, I will, in about three seconds, together with all of our users.

## How to run

Run the program with Python 3:

    python3 main.py

Running `python3 main.py` writes the entry line (plus a trailing
newline) to `/output/entry.txt` by default — that is the destination
the program uses whenever nothing else is specified. If you would
rather send the line to a different file, set the `OUTPUT_PATH`
environment variable before running it; the value of `OUTPUT_PATH`
is the destination file the entry line gets written to instead:

    OUTPUT_PATH=/tmp/entry.txt python3 main.py

## About this entry

This is a one-line entry for the "Famous Last Words Before Prod
Breaks" bounty on make.fun. The joke is the classic last thing said
right before a production incident: total confidence that the change
was tested, one heartbeat before every user finds out it was not.
