# Dec 23 restart — after drop-off

Sleepless-night rules: one block, one number to report, then rest.
Two Sum is already done. Do not redo it.

## 0. File check (2 min, before any timer)

In your `ai-engineering-sprint` folder on your MacBook:

```bash
ls
```

You need exactly: `day01_timed_problems.py` and `notes-day01.md`.
If a download added extra words, rename it to exactly that name.
If the files are only on your phone: open muse.ai on the laptop,
open our chat, download them there into that folder.

## 1. Valid Anagram (15 min)

Hint only: count letters in the first string in a dict, then subtract
for the second. A count going negative, or anything left over, means
not an anagram. Check lengths first — that alone can end it early.

Run: `python day01_timed_problems.py`
Write the time/space complexity under the function.
Stuck at 15 min: note where, move on. That is data, not failure.

## 2. Best Time to Buy and Sell Stock (15 min)

Hint only: one pass. Track the lowest price seen so far and the best
profit if you sold today. Update both as you go — no nested loops.

Run the self-checks again, write the complexity line.

**Report to Luna: self-checks passing, x/8.** That number is the gate.

## 3. Five interview answers (25 min)

In `notes-day01.md`. Say each aloud first, then 2–3 sentences.
Imperfect and written beats perfect and in your head.

## 4. Close Day 1 (5 min)

```bash
git add day01_timed_problems.py notes-day01.md
git commit -m "Day 1 close-out: timed problems and interview answers"
git push
```

Send Luna: self-checks x/8, answers done, pushed. Day 1 is closed.

## 5. Break — non-negotiable today

Eat. Rest. Nap if you can. This is in the plan, not a reward for
finishing early.

## 6. Only if you have it in you: tracker core

Files: `day02_tracker.py` and `test_day02.py` (same transfer steps,
exact names, same folder). Order: validation → add/total → save/load.
CLI polish can wait. Run after each stub:

```bash
python -m pytest test_day02.py -q
```

Report the passing count, whatever it is. Partial and verified beats
a heroic collapse. We protect Dec 27–31, not today's pride.
