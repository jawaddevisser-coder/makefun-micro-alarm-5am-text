# Check

Local grader-style checks for this entry. Reproduce with:

```sh
# copy the repo read-only, run twice as nobody from cwd=/, compare bytes
cp -r alarm-5am-text /tmp/alarm-check && chmod -R a-w /tmp/alarm-check
mkdir -p /tmp/alarm-out1 /tmp/alarm-out2 && chmod 777 /tmp/alarm-out1 /tmp/alarm-out2
cd / && sudo -u nobody env MAKEFUN_OUTPUT_DIR=/tmp/alarm-out1 python3 -P -s /tmp/alarm-check/main.py
cd / && sudo -u nobody env MAKEFUN_OUTPUT_DIR=/tmp/alarm-out2 python3 -P -s /tmp/alarm-check/main.py
cmp /tmp/alarm-out1/entry.txt /tmp/alarm-out2/entry.txt
wc -c /tmp/alarm-out1/entry.txt
```

Expected:

- Both runs exit 0.
- Outputs byte-identical.
- `entry.txt` is UTF-8, one line, 99 characters plus a trailing newline
  (100 bytes), within the 1-140 character gate.
- The line ends with a period.
- `.makefun/freshness.json` is exactly 287 bytes including the final LF.
- README carries the three linked make.fun badges (competition, rank,
  reward) at the top, plus title, description, and bounty link.
- LICENSE starts with `SPDX-License-Identifier: MIT`.
