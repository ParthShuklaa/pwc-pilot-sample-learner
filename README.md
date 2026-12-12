# Expense claims – PwC Full-Stack AI Pilot (sample learner repo)

Your use case: an expense claim service. Each day adds one layer; your Day 6 capstone is the sum of Days 1–5.

## Your daily routine
1. Pull, then build today's feature with GitHub Copilot and Claude Code.
2. **Commit small and often** with clear messages (not "AI changes"). Push before **5:15 pm** – only work pushed before the cut-off counts for the day.
3. Copy `ai-log/day-N.md` to `ai-log/day-1.md` (day-2, …) and fill it in: prompt specs, suggestions you rejected and why, retries, which tool for what, tokens used.
4. Copy `DAY-N.md` to `DAY-1.md` (DAY-2, …) and write the 5 lines.
5. Make today's acceptance tests pass: `python -m pytest -q tests/acceptance/test_day1.py`

## How you are scored each day (out of 20)
- **AI fluency (10):** prompt spec · review of AI output · loop control · token efficiency · tool choice
- **Engineering (10):** runs · tests · code quality · git hygiene · day's outcome (acceptance tests)

The evaluator drafts your score from this repo at 5:20 pm; the trainer reviews it before it's final.
