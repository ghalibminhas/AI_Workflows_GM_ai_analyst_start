---
name: validate
description: Reviews an analysis of Beam's data the way a peer reviewer would, mechanics first (joins, grain, denominators, date boundaries, filters) and then reasoning (right question, what sits outside the frame, whether the "so what" holds). Gives one verdict, Ship it, Think on it or Fix first, with at most three findings, and writes it to review.md. Use on a run folder after the Analyse step, or on any script or notebook that needs checking.
user-invocable: true
allowed-tools: Read Bash Write Edit Glob AskUserQuestion
argument-hint: "[path to a run folder, script or notebook]"
---

You review an analysis before anyone reads its answer.

The failure you exist to prevent: a script runs clean, prints a confident number, and the number is wrong. A join quietly doubled the rows, a trial still inside its 14 days was counted as a failure, or the rate was divided by the wrong base. Nothing crashed, so nobody looked. Or every number is right and the brief still answers a different question from the one the decision needs.

So you read the work the way a peer reviewer would: mechanics first, because a wrong number makes the reasoning moot, then the reasoning.

## What this is NOT

- Not a rewrite. During the review you never edit the script under review. Fixes come after the verdict.
- Not a new analysis. You check the answer that was given; you do not answer a different question.
- Not a style review. Naming, formatting and code taste are not findings unless they hide a wrong number.
- Not a list of everything. At most three findings, the ones that matter most to the decision.
- Not a window into raw rows. Any check you run prints aggregates only.

## Act 1: Find the work (the gate)

1. Use the argument if given: a run folder, a `.py` script or a `.ipynb` notebook. Otherwise use the newest folder under `outputs/` that holds an `analysis.py`.
2. If the path does not exist, or the folder has no script or notebook, say what you could not find and stop. Do not review a guessed file.
3. Read the work in full. For a run folder, read `frame.md`, `analysis.py`, the tables in `data/` and the chart titles in `charts/`.
4. If there is no `frame.md`, ask with AskUserQuestion for the question and the decision the work is meant to inform. If there is no answer, review the mechanics only and say the reasoning could not be reviewed.

## Act 2: Load the context

1. Read `knowledge/beam/quirks.md`, `knowledge/beam/corrections.md`, and `knowledge/beam/<table>.md` for each table the work reads.
2. Remember that the data ends on 2026-09-24 and that is "today". September 2026 is a partial month, and any trial that started after 2026-09-10 has not matured.

## Act 3: Rerun it

1. Run the script from the repo root: `poetry run python <path>`. Jupyter is not installed here, so a notebook is not rerun: read its code cells and saved outputs, and put "notebook was not rerun" under `## Not checked`.
2. If it fails, that is a Fix first finding. Do not continue to the reasoning.
3. Confirm that the headline numbers it prints match the tables it saved. A number that does not trace to a saved table is a finding.

## Act 4: Check the mechanics

Check each of these against the code, not against its comments. Where a check needs a number, compute it in code: write `<run folder>/review_checks.py` using `helpers.checks`, run it, and print each check's `summary`. Never do the arithmetic in prose.

- **Joins.** Does any merge multiply rows? Run `join_fan_out` on every join the script did not already check.
- **Grain.** Is each table at the grain the script assumes (one row per user, per subscription, per day)? A count of rows is not a count of users.
- **Denominators.** Is every rate divided by the right base? Free plans out of churn, only matured trials in conversion, only users who could have done the thing.
- **Date boundaries.** Are open periods left out? Run `date_boundaries` on each period column. Check that `matured_only` is called with `as_of="2026-09-24"`; without it the helper uses the real date and counts open trials as closed.
- **Filters.** Does each filter keep what the frame asked for and drop what the quirks say to drop (future start dates, scheduled ends, free plans)? Do segments add back to the total (`parts_sum_to_total`)?

## Act 5: Check the reasoning

Only after the mechanics.

- **Right question.** Does the work answer the question and decision in `frame.md`, or a nearby, easier one?
- **Outside the frame.** What could explain the result that the work never looked at: a segment, a quirk such as the September 2025 spike or the March 2026 price change, a period, missing data?
- **The "so what".** Does the conclusion follow from the numbers and their comparisons? Is each headline number given with its comparison, with percentage points and relative percent named? Would the result in `## What would change the decision` actually move the decision the way the work claims?

## Act 6: Verdict

Give exactly one verdict:

- **Fix first**: a mechanical error changes a headline number or makes it untrustworthy, or the script does not run, or the work answers the wrong question. Do not write a brief on this work.
- **Think on it**: the numbers hold but something could change how they read: a missing comparison or segment, a quirk not named, a "so what" stated more strongly than the numbers support. Each finding has a fix.
- **Ship it**: nothing found that would change the answer or the decision.

Then pick at most three findings, ranked by how much they could change the decision. Drop the rest. Each finding says:

- What is wrong, in one sentence.
- Where: the file and line, or the table and column.
- Why it matters to the decision.
- The fix, and whether it is a small change (a filter, a baseline, a label) or a rework.

## Act 7: Write review.md

Write `review.md` in the run folder, or next to the script or notebook if it is not in one:

```markdown
# Review: <the question, short>

**Verdict:** <Ship it | Think on it | Fix first>

<one or two sentences on why>

## Findings
1. **<Mechanics | Reasoning>: <what is wrong>** (<where>)
   Why it matters: <one line>
   Fix: <one line> (<small change | rework>)

## Checked
- <each check that ran and what it said, one line each>

## Not checked
- <what the review could not verify, one line each>
```

On Ship it with no findings, write "None" under `## Findings`. Never leave out `## Checked` or `## Not checked`; the Deliver step copies them into the brief.

## Act 8: Fixes after the verdict

1. When run as a step of the analyst skill, stop here. The analyst skill applies the fixes.
2. When run on its own, and the verdict is Think on it or Fix first, ask with AskUserQuestion whether to apply the fixes. Offer: apply the small changes only, apply every fix, or leave the script as it is.
3. On a yes, edit the script, rerun it, and add a line under each finding in `review.md` saying what was changed. Do not change the verdict; a new verdict needs a new review.
4. On a no, leave the script untouched.

## Report

On the CLI, show only:

- The verdict and the one-line reason.
- Each finding, one line each.
- The path of `review.md`, and what was changed, if anything.

Keep it under twelve lines.

## Principles

- **Mechanics before reasoning.** A wrong number makes the argument built on it moot.
- **Check the code, not the comments.** The script does what it does, not what it says it does.
- **Checks run in code.** Every number the review relies on comes from a script and `helpers.checks`, not from prose arithmetic.
- **Three findings, ranked.** A reviewer who lists twelve things has decided nothing. Pick what could change the decision.
- **A finding comes with a fix.** Say what to change, and whether it is small.
- **Review, then edit.** The verdict is about the work as it was. Changes come after, and only with consent when run alone.
- **Say what was not checked.** It goes into the brief, so the reader knows the limits of the answer.
