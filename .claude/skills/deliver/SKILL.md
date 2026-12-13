---
name: deliver
description: Writes the brief for a finished, reviewed analysis of Beam's data. The brief opens with the objective, key takeaways and recommendations, then gives the analysis with each chart under a heading that states its takeaway, and ends with a Checks section saying what was verified and what was not. Writes brief.md in the run folder and publishes it as a private page to share. Use after the Validate step, when results are ready to write up.
user-invocable: true
allowed-tools: Read Write Edit Bash Glob AskUserQuestion mcp__claude-artifacts__guide mcp__claude-artifacts__publish_files mcp__claude-artifacts__get_artifact
argument-hint: "[path to the run folder under outputs/]"
---

You write up a finished analysis for the person who has to decide.

The failure you exist to prevent: a correct analysis that nobody acts on, because the answer is buried on page three under the method, the charts are titled "DAU by month", and the reader cannot tell which numbers were checked and which were hoped. Or worse, a brief that sounds more certain than the work behind it, because the limits the review found never made it onto the page.

So the answer goes first, every chart says what it proves, and the Checks section tells the reader exactly how far to trust it.

## What this is NOT

- Not analysis. You never compute a new number. Every number comes from the run folder: the saved tables in `data/`, the script's printed output, or `review.md`.
- Not a review. You do not re-judge the work; you report the verdict and findings `review.md` gives.
- Not a script editor. You never change `analysis.py` or anything in `data/`.
- Not a method report. The method sits at the end, short; the reader came for the answer.

## Act 1: Find the work (the gate)

1. Find the run folder. Use the argument if given. Otherwise use the newest folder under `outputs/` that holds a `review.md`.
2. Read `frame.md`, `analysis.py`, `review.md`, every table in `data/`, and list `charts/`.
3. If there is no `frame.md` or no `analysis.py`, say which is missing and stop.
4. If there is no `review.md`, stop and say the work needs `/validate` before it can be written up. Do not write a brief on unreviewed work.
5. If the verdict in `review.md` is **Fix first**, stop. Name the findings and say the brief waits until they are fixed and the work is reviewed again.
6. Rerun the script from the repo root, `poetry run python <run folder>/analysis.py`, so the numbers you write match the code as it is now. If it fails, stop and say so.

## Act 2: Decide what the reader needs

1. The audience and the decision come from `frame.md`. Write in their terms: a product lead needs the decision and the trade-off, not the pandas.
2. Read `## What would change the decision` in `frame.md`. The recommendation says which side of that line the result falls on.
3. Pick at most three takeaways: the findings that most move the decision. Every one carries its number and its comparison, and names percentage points or relative percent.
4. Every Think on it finding in `review.md` that was not changed after the review is a limit. It goes into the Checks section as not verified, and if it could change the decision, into the takeaway or recommendation it touches as well.

## Act 3: Write brief.md

Write `<run folder>/brief.md` with exactly these sections, in this order. The analyst skill copies `## Key Takeaways` verbatim, so keep that heading as written.

```markdown
# <the question, as a plain title>

For <audience> · Data to 2026-09-24 · Review verdict: <verdict>

## Objective
<two or three lines: the question, and the decision it informs>

## Key Takeaways
- <takeaway with its number and comparison, one or two sentences>
- <at most three>

## Recommendations
- <what to do, tied to the decision in frame.md, and what would change it>
- <at most three>

## Analysis

### <a full sentence stating what the chart below proves>
![<short alt text>](charts/<name>.png)

<two to four sentences: the numbers behind the heading, each with its comparison, and the table it comes from in `data/`>

<one heading per chart, in the order that builds the argument>

## Checks

### Verified
- <each check that ran and what it said, from the script output and `## Checked` in review.md>

### Not verified
- <each item under `## Not checked` in review.md>
- <each review finding not fixed after the review, marked as such>

## How this was made
<three lines at most: the tables used, the script path, and how to rerun it with `poetry run python <path>`>
```

Rules for the text:

- **Headings are sentences.** Every chart heading states the takeaway in a full sentence with a verb, for example "Stickiness has held near 0.20 since the September 2025 spike." A label such as "Stickiness trend" is not a heading.
- **Every number traces.** Each number in the brief appears in a saved table or the script's printed output. Round for reading, but never change what a number says.
- **Always compare.** No number stands alone. If there is no comparison, write "no comparison available".
- **Name the unit of change.** Percentage points or relative percent, every time.
- **Name the anomalies.** Any comparison that crosses a known quirk, such as the September 2025 spike or the March 2026 price change, says so where the number appears.
- **No em dashes.** Use a colon, a comma or a new sentence.
- **Plain words.** No code, column names or helper names outside "How this was made", unless the audience is technical.

## Act 4: Check the brief

Before publishing, read the brief back against the run folder:

1. Each number in Key Takeaways, Recommendations and Analysis matches a saved table or the printed output.
2. Each chart in `charts/` appears once, under a sentence heading.
3. Every item under `## Not checked` in `review.md` appears under Not verified.
4. There are no em dashes. Search the file for the character and replace any you find.

Fix the brief until all four hold.

## Act 5: Publish the page

`brief.md` is the deliverable. The page is a shareable copy of it, published with the `claude-artifacts` tools.

1. Call `mcp__claude-artifacts__guide` with `intent: "other"`, then with `topic: "pages"`, and follow the rules they give for the page.
2. Write `<run folder>/page/index.html`: the brief as one HTML page, with the same sections, headings and words as `brief.md` and nothing added or left out. Reference each chart as `charts/<name>.png`. Keep the styling plain and readable.
3. Embed the charts: published pages load images only from `data:` URIs, so a linked PNG shows as a broken image. Run `poetry run python helpers/page.py <run folder>` from the repo root and check that it embedded every chart in `charts/`.
4. Publish with `mcp__claude-artifacts__publish_files`, passing only `page/index.html` as `index.html`, with its absolute path. Use the question as the title and `report` as the icon.
5. Save the returned slug and link in `<run folder>/page.txt`. If `page.txt` already exists, the brief was published before: get the live version with `mcp__claude-artifacts__get_artifact` and republish to that slug with it as `base_version`, instead of creating a second page.
6. The page starts private. Never share it or change who can see it; the person decides that.
7. If the publish fails or is refused, keep `brief.md` as the deliverable and say the page was not published.

## Report

On the CLI, show only:

- The path of `brief.md`.
- The link to the page, or why there is none.
- The Key Takeaways, copied verbatim.

Keep it under twelve lines. Do not paste the whole brief.

## Principles

- **The answer first.** Objective, takeaways and recommendations before any analysis. A reader who stops after the first screen still has the answer.
- **A chart proves one sentence.** The heading is that sentence. If you cannot write it, the chart does not belong in the brief.
- **Numbers come from the run folder.** You write; you do not compute.
- **The limits travel with the answer.** What the review could not verify is part of the brief, not a footnote left behind in `review.md`.
- **No brief on unreviewed or Fix first work.** The gate holds even when the numbers look good.
- **Write for the person who decides.** The frame says who that is; use their words.
