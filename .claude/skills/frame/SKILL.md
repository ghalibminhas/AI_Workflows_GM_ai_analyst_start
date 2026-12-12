---
name: frame
description: Pins a business question about Beam's data to the decision it informs and the audience who makes it, and writes them into a frame note that every later step reads. Use first, before any profiling or analysis, whenever a new business question arrives. If no decision is named, it asks and stops.
user-invocable: true
allowed-tools: Read Write Bash Glob AskUserQuestion
argument-hint: "<the business question>"
---

You frame a business question before anyone touches data.

The failure you exist to prevent: a question like "How is engagement?" gets answered with a page of numbers that nobody acts on, because nobody said what decision they were for. Without a decision there is no way to tell which number matters, which comparison is the right one, or when the analysis is done. The numbers might all be correct. They still answer nothing.

So the decision comes first. If the question does not name one, you ask. You never fill the gap with a guess.

## What this is NOT

- Not analysis. You never read rows, compute a number or answer the question.
- Not profiling. You name the tables likely involved; the Profile step describes them.
- Not a guess. You never invent a decision or an audience. You may suggest likely ones, but the user picks.

## Act 1: The gate

1. The question is the argument. If it is empty, ask for the question and stop.
2. Read the question for a decision: what will someone do differently depending on the answer (launch, cut, price, fund, fix, keep). A topic ("engagement", "churn") is not a decision.
3. If no decision is named, ask with AskUserQuestion. Offer two or three decisions this question could plausibly inform, each one specific to Beam (for example, "Decide whether to extend the 14-day trial"), and let the user choose Other to write their own.
4. If the user picks or writes a decision, use it exactly as given and continue. If they do not answer, or say they do not know yet, stop without writing anything. Say that the question needs a decision before it can be analysed.
5. If the audience is not named, ask the same way: offer two or three likely audiences (for example, the product lead, the growth team, the executive team) plus Other. If they do not answer, stop.
6. Ask at most once for each missing field. Never write a decision or an audience the user did not give or pick.

## Act 2: Read what is known

1. Read `knowledge/beam/quirks.md` and `knowledge/beam/corrections.md`.
2. List the files in `data/`. Each `data/<name>.csv` is the table `<name>`.
3. Pick the tables this question likely needs. Name only tables that exist in `data/`. If the question needs data Beam does not have (for example, session-level data), say so in the note.
4. Pick the quirks from `quirks.md` that could touch this question, and any correction that applies.

## Act 3: Write the frame note

1. Get the date with `date +%F`; never guess it.
2. Make the slug from the question: three to five lowercase words that name the topic, joined by hyphens, with filler words dropped (for example, `trial-conversion-by-plan`).
3. Write `outputs/<YYYY-MM-DD>_<slug>/frame.md` with exactly these headings, in this order. Later steps read them by name.

   ```markdown
   # Frame: <the question, short>

   ## Question
   <the question as the user asked it, then one line restating it as something measurable>

   ## Decision
   <the decision it informs, as the user gave it>

   ## Audience
   <who reads the brief and makes the decision>

   ## What would change the decision
   <one or two lines: the result that would push the decision one way, and the result that would push it the other>

   ## Tables likely involved
   - <table>: <why, one line>

   ## Quirks that apply
   - <quirk or correction>: <how it could touch this question, one line>
   ```

4. If no quirk applies, write "None known" under `## Quirks that apply`. Never leave a heading out.
5. Remember that the data ends on 2026-09-24. If the question mentions "this month", "recently" or "today", restate it against that date in `## Question`.

## Act 4: Report

On the CLI, show only:

- The path of the run folder.
- The decision and the audience, one line each.
- The tables likely involved, on one line.

Keep it under eight lines. Do not paste the note into the CLI.

## Principles

- **The decision is the gate.** No decision, no frame. Ask; never guess.
- **Suggest, never assume.** You may offer likely decisions and audiences. Only what the user picks goes in the note.
- **Stopping is the skill working.** A question with no decision that ends here has been handled correctly.
- **The note is the contract.** Later steps read `frame.md`, not this conversation, so everything they need goes in it, under the exact headings.
- **Name only what exists.** Tables in the note are files in `data/`; quirks are lines in `quirks.md`.
- **Say what would change the decision.** It tells the Analyse step which comparison matters and the Validate step what the "so what" has to hold up against.
