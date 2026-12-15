# Strategy

Bounty: The 5 A.M. Alarm Clock Text-Off ($2, top 3). Gate: `/output/entry.txt`
UTF-8, 1-140 characters. Judge criteria, in order: (1) a text an alarm clock
would send at 5 a.m., (2) a fresh laugh, not a tired pun, meme, or plain
tired complaint, (3) one machine text ending with a period, (4) a cheerful,
faintly smug appliance voice, (5) lands on the first read.

## Line

> It's 5 a.m. I bet the fridge you'd be downstairs in five, so please don't make me lose to a fridge.

99 characters, single line, ends with a period.

## Why this angle

- Anchored on criterion 1 immediately: "It's 5 a.m." plus a wake-up errand
  (downstairs in five) that only an alarm clock would demand.
- Fresh engine instead of snooze material: the clock has a social life and a
  wager with another appliance. The joke is the clock's pride, not the
  owner's tiredness, so it avoids the plain-complaint trap.
- Smug appliance voice: it has already placed the bet and treats the owner
  as the unreliable party in its kitchen rivalry; "please" keeps it cheerful
  rather than scolding.
- Lands first read: bet stated, stakes stated, punch is the repeated
  "fridge" at the end, which also closes the loop without explanation.
- Rejected directions: snooze-button puns and "five more minutes" lines
  (named as tired in the brief), sun-race bragging (closer to stock morning
  pep talk), and snore-counting (a complaint in disguise).

## Program

`main.py` is stdlib-only and deterministic. It writes the line plus a newline
to `$MAKEFUN_OUTPUT_DIR/entry.txt`, then `/output/entry.txt`, then the
script folder, catching `OSError` at each step. A small guard re-checks the
gate (1-140 chars, single line, ends with a period) before writing.
