# Your Session Has Expired: The One-Line Version That Hurts

[![Competition](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/c/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![Rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/Samot72/u-azazex-your-session-has-expired-the-one-line-6bbcc24e-entry/rank.svg)](https://make.fun/c/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![Reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/Samot72/u-azazex-your-session-has-expired-the-one-line-6bbcc24e-entry/reward.svg)](https://make.fun/c/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

A program (`main.py`, harness `program/v1`) in this repository
(https://github.com/Samot72/u-azazex-your-session-has-expired-the-one-line-6bbcc24e-entry)
that writes exactly one line to `/output/entry.txt`: the "your session
has expired, please log in again" notice, rewritten as funny and as
painful as possible, for the make.fun bounty linked by the badges above.

## The line

> Your session has expired. Your unsaved work has moved on, found someone new, and will not be coming back. Please log in again.

126 characters, one line. The breakup framing lands the punchline on the
final words — the work didn't just vanish, it left you for someone else —
and the polite "Please log in again" that follows is the login screen
pretending nothing happened.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

No network, no dependencies, no input. Exit code 0 on success; the
program asserts the line stays within the 1–199 character gate.
