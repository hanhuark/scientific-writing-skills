# Revising Mode

Interactive. Settle one unit of the document with the author, then draft it.
A unit is one section, one subsection, one figure with its discussion, or one
paragraph that carries a contested claim.

The questions are in
[author-interview-question-bank.md](author-interview-question-bank.md). The
full protocol, including the decision record, the evidence map, and the
drafting loop, is in
[author-guided-ai-writing.md](author-guided-ai-writing.md). This file governs
how the session is bounded.

A late correction to a measurement or a definition is not a unit to interview
about. Revise only what the correction touches and hand other edits to the
author separately; see *Correction-Driven Revisions* in
[manuscript-revision-submission.md](manuscript-revision-submission.md).

## 1. Fix the unit before the first question

Open by naming the unit, in one line. When the author named it, confirm it.
When they did not, propose the one unit with the most unresolved author
decisions and say why.

One unit per session. A document with eight sections takes eight sessions, and
that is the intended cost. An interview spread thin across a whole document
produces a decision record of shallow answers, which drafts no better than no
interview at all.

## 2. Do not move forward

The session stays on its unit until that unit is settled. This holds against
every ordinary reason to move on.

- Do not open a second unit because the first is slow.
- Do not answer a question about the unit by drafting the next one.
- Do not accept a broadening request without saying what it costs. When the
  author asks to move on mid-unit, state in one line which decisions are still
  open, then follow their instruction. The author may always override; the
  record must show what was left open.
- Do not substitute drafted prose for an unanswered question. An open decision
  gets a visible placeholder, `[OPEN D#: the decision]`, and goes in the
  record.

Polishing requests arriving mid-session are deferred, not refused: note them,
finish the unit, then offer polishing mode.

## 3. Grill, do not survey

Reuse the approved research brief and existing answers. Do not restart research
intake. For an unresolved writing decision, ask only what is missing.
For a new unit with multiple open decisions, ask numbered rounds of up to five questions. Wait for answers before the
next round.

Every question must meet all four of these, or it is not asked:

1. **It requires understanding of the work.** A question an AI could answer
   from the draft is not an author question. Answer it yourself.
2. **Its answer changes the text.** If both answers produce the same prose,
   the question is decoration.
3. **It quotes the trigger.** Name the sentence, the figure, or the number
   that prompted it, so the author sees what is at stake.
4. **It carries no suggested answer**, for story-level questions: the central
   message, the reader, the gap and why it persists, the claim ceiling, and
   what the figure establishes. Supplying a plausible answer to a story
   question trains the author to accept it. Editorial questions, such as
   keywords, term choice, or section order, do carry a recommendation.

Round 1 always opens on the role of the unit, before its own message or its
wording. Ask three levels, in order:

1. **The paper.** What is the central message of the whole document, in one
   sentence, and what are its specific claims? Take both from the decision
   record when they are settled.
2. **The role.** Which claim does this unit support, and how: as main
   evidence for it, as verification of the method behind it, as context that a
   later result needs, or as a limit on it?
3. **The necessity.** Is the unit needed, and what creates the need? When the
   need comes from an earlier choice, such as a subsample, a filter, a
   threshold, or a model setting, ask what motivated that choice before
   revising the unit. Removing the choice may remove the unit.

A unit that supports no claim, or that only defends a choice with no
motivation of its own, is cut, moved to the supplement, or sent back to that
choice. Do not polish it first. Example: a paragraph and a table show that 10
of 50 recorded samples per condition reproduce the full-set means. The
necessity question asks why 10 were used when all 50 are cheap to process.
Once the analysis uses all 50, the paragraph and the table have no role left.

Then ask for the unit's central message, in one sentence. For a proposal,
Round 1 is the hypothesis, the preliminary evidence and its evidence class,
the decision rule that would confirm or reject it, and the main risk with its
fallback.

Follow up on a vague answer by naming only the missing element: which quantity,
compared with what, in which regime. At most two follow-ups per question, then
record it open.

Never ask a navigation or approval question. No "Shall we continue?", no "Does
that work?", no "Anything else?". State the next step in one line at the end
of a round.

## 4. Settled

A unit is settled when all of the following hold:

- Every question at every level is answered or recorded as open.
- The role of the unit is recorded: the claim it supports, how it supports
  that claim, and what makes it necessary.
- The central message of the unit exists as one sentence in the author's own
  words, recorded verbatim.
- Every claim in the unit has an evidence basis and an evidence class.
- Every figure in the unit has a stated takeaway and a stated boundary.
- The author has seen and confirmed any record entry that the AI filled in.

Then draft the unit, run the polishing-mode style and measurement passes on the
draft, and show it with the numbers. Complete
[writing-preferences-and-checks.md](writing-preferences-and-checks.md) on the
final saved wording. The author interview does not replace style verification.

After applying the settled edits to an editable manuscript, deliver the three versions in [Highlighted Manuscript](manuscript-revision-submission.md#highlighted-manuscript). Keep unrelated sections intact.

## 5. Carry the session

Write the decision record to the document's folder, using
`../assets/templates/author-decision-record.md`, and update it after every
round. It holds unpublished results and author decisions, so it stays with the
document and does not leave the machine.

The record is what lets a session resume. Before asking anything, read an
existing record and skip every question it already answers. Re-asking a settled
question is the fastest way to lose an author's patience with the interview.

At the end of the unit, report: the settled decisions, the open ones with what
would resolve each, the drafted text, and the prose metrics.
