# Reader-Perspective Review

Two reviewer modes, run as a clarity gate before a document is called finished.
Both read the document as someone who was not in the room while it was written.

The failure these modes exist to catch is not a wrong sentence. It is a correct
sentence that only the authors can read, because its meaning lives in the
project's development history rather than on the page. That history is
invisible to the author, who cannot unknow it, so the check has to be run
deliberately and from a named seat.

Run both modes. They catch different defects, and a passage can clear one and
fail the other.

---

## Mode 1: Professional reviewer

**The seat.** A journal reviewer, handling editor, or proposal panelist. Holds
the technical background: reads the equations, knows the instruments, has
published in the field. Has never seen the dataset, the analysis scripts, the
internal file names, the lab's conventions, or any earlier draft. Reads the
document once, in order, at speed, and forms a judgment.

**What this reviewer cannot do.** Look up an internal convention. Ask the
authors what a number refers to. Infer a definition from a figure the text
does not connect to the sentence. Recover a term's meaning from the release
repository.

**The gate.** Every sentence must be readable from the document alone.

### Checks

- **Unexplained internal quantities.** A number that is meaningful only inside
  the authors' own pipeline. Ask of every bare number: what does the reader do
  with it? If the answer is "nothing, it is a provenance detail", move it to
  the data release or cut it. If it is load-bearing, state what it is and why
  it matters, not just its value.
- **Terms the field does not use.** A phrase that exists only in this project.
  Distinguish from established field terminology, which stays. See
  `Terms The Reader Cannot Look Up` in the author style.
- **Reported but unused.** A measurement, class, sensor, or label that the text
  introduces and the analysis never consumes. Either report its result or do
  not introduce it. Naming an input and then dropping it reads as a missing
  result, not as thoroughness.
- **Terms the paper runs on but never defines.** The highest-frequency words
  are the most exposed, because familiarity inside the project hides them.
- **Arithmetic the reader cannot reconcile.** Two counts that differ with no
  stated reason invite a reviewer comment every time.
- **Claims whose scope is invisible.** A result stated generally when it was
  measured on one holdout, one facility, or one fluid.
- **Residual development history.** Sentences that answer an objection raised
  in an internal review, defend a choice no reader questioned, or compare
  against an earlier version of the analysis. See `Defensive Qualification`.

### Worked case

> **Before:** The illuminated channel spans image rows 287 to 550.

A reviewer asks: what is an image row, counted from where, and what do I do
with 287 and 550? The numbers are pipeline provenance. What the reader needs
is the physical fact the numbers encode, which is that the 5.0 mm channel
height fills a known part of the frame and therefore sets the length scale.

> **After:** The channel height fills the central part of each frame and sets
> the length scale, at 19.01 µm per pixel.

The calibration survives, the internal row indices go to the data release.

---

## Mode 2: Layman reviewer

**The seat.** A senator or congressional staffer, a program officer outside the
technical area, a journalist, a sponsor's executive, an engaged neighbor. Cares
whether the work matters. Has no fluid mechanics, no machine learning, and no
patience for a sentence that must be read twice.

**What this reviewer reads.** The title, the abstract's first few sentences,
and the conclusion's last few. Rarely more. Those passages carry the entire
burden of significance.

**The gate.** From the opening alone, this reader can say what the work is for,
why it is hard, and what difference it makes. If the opening is accurate and
complete but this reader cannot answer those three, the opening has failed,
and its accuracy does not rescue it.

### The three-beat opening

A high-level passage earns its opening in three beats, in this order:

1. **The topic matters,** stated through what it is used for, in applications a
   non-specialist already recognizes. Name the applications; do not gesture at
   them.
2. **Studying it is hard,** stated as the specific obstacle, not as a general
   difficulty.
3. **This work addresses that obstacle,** stated as what the work makes
   possible.

Beat 1 names recognizable things. Power generation, refrigeration, electronics
cooling, and spacecraft thermal control are recognizable. "Compact two-phase
heat sinks" is not, to this reader.

### Checks

- **An opening that starts inside the mechanism.** A first sentence built on
  nucleation density, coalescence, or a vapor blanket has already lost this
  reader. Mechanism is beat 3's business, not beat 1's.
- **Significance asserted but not shown.** "Central to" and "critical for" are
  assertions. The applications themselves are the evidence.
- **An abstract that is a methods summary.** A list of what was measured, with
  what instrument, at what rate, answers none of the three questions.
- **A conclusion that stops at the finding.** What should a reader do with it,
  or what does it make possible?
- **Undefined jargon in the first three sentences.** Every term here must be
  one this reader already owns.
- **Beats out of order.** Difficulty before importance reads as a complaint.

### Worked case

> **Before:** Flow boiling removes high heat fluxes at a nearly constant wall
> temperature. That combination is central to electronics cooling and compact
> two-phase heat sinks. Its performance rests on nucleation density, bubble
> growth rate, and coalescence into a vapor blanket. Measurement of those
> bubbles during operation remains the difficulty.

Four sentences, and this reader has met `heat flux`, `wall temperature`,
`two-phase heat sinks`, `nucleation density`, and `coalescence` before learning
why any of it matters. Beat 1 is compressed into half of sentence 2; beat 3 is
absent.

> **After:** Flow boiling carries heat away by turning liquid into vapor, which
> makes it central to power generation, refrigeration, advanced electronics
> cooling, and spacecraft thermal control. Its limit is set by the bubbles at
> the heated surface, which are difficult to measure while the system runs.
> This work measures those bubbles ...

Beat 1 names four recognizable applications. Beat 2 states the specific
obstacle. Beat 3 opens the contribution. The mechanism detail moves later,
where the technical reader needs it and this reader has stopped reading.

---

## Running the modes

Run after the structure is final and before the claim-and-evidence pass, so
that a sentence rewritten for clarity is still checked for its evidence class.

1. Extract the prose. Read the whole document in the professional seat and list
   every sentence that fails its gate, with the question the reviewer would
   ask. Do not fix anything yet.
2. Re-read the title, abstract, and conclusion in the layman seat. Score the
   three questions explicitly. Record which beat is missing or out of order.
3. Fix, lowest-risk first: cut what is reported but unused, replace internal
   quantities with the physical fact they encode, define the load-bearing
   terms, then rebuild the opening to the three beats.
4. Re-read the opening in the layman seat after rebuilding it. An opening
   rewritten for beat 1 routinely loses beat 3.

Neither mode may strengthen a claim, change a number, or drop a limitation that
bounds a claim. Clarity edits are subject to the claim-and-evidence pass exactly
as style edits are. A sentence that became easier to read and also became
broader is a defect.

**Report** both seats separately. A passage can pass the professional gate and
fail the layman one, and the repairs differ: the professional reviewer's
defects are usually removals, while the layman reviewer's are usually
additions at the opening.
