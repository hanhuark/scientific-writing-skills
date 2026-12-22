# Reader-First Technical Style

Apply this style by default to every technical manuscript, proposal, review,
report, response letter, and figure discussion.

The purpose of technical writing is to help an intended reader understand the
work. Correctness and completeness matter, but a sentence that attempts to
carry every qualification, attribute, and exception can hide its central point.

- State one paragraph purpose early, normally in its first sentence.
- Build each later sentence from the preceding one: evidence, mechanism,
  comparison, limitation, or implication.
- Use ordinary field terminology and literal verbs. Introduce a specialized
  term only when it changes the meaning.
- Let the main clause carry the key message. Cut or relocate trailing attribute
  lists that merely make a sentence sound complete.
- Explain equations through governing balances and processes, not by listing
  their variables.
- State a limitation once, beside the claim it bounds, and explain its
  consequence. Do not add default hedges that deny a claim no reader made.
- Describe figures through what they show, the observed trend, the explanation,
  comparison, and a bounded takeaway.
- Synthesize literature by mechanism, method, evidence, or gap.

Avoid generic openers, empty transitions, unsupported novelty, repeated
conclusions, coined labels, modifier-heavy titles, broad verbs such as enable
or establish, and em-dash clauses. Preserve numbers, units, equations,
citations, definitions, evidence-specific hedging, and claim boundaries.

## Common Defaults

These defaults follow ordinary technical-writing practice. Apply them to every
document unless the target journal, sponsor, template, or user specifies
otherwise.

### Language, units, and numbers

- Use US English spelling and punctuation consistently.
- Use SI units. Put a space between a number and its unit, as in `10 kW`,
  `95 °C`, and `3.2 mm`. Write a percentage and an angle without the space, as
  in `5%` and `30°`.
- Set variable symbols in italics and units in roman type.
- In LaTeX, write a numeric range with an en dash (`2--6~L/min`), set every unit with one markup instead of mixing Unicode superscripts with math-mode exponents (`W/cm$^2$`, not `W/cm²` in one place and `W/cm$^2$` in another), and tie each number to its unit with a nonbreaking space. A hyphenated range reads as a minus sign, and mixed markup renders in two fonts.
- Keep semicolons and colon-introduced clauses rare in running prose. Split a
  long chain into separate sentences.

### Words and claims

- Match the verb to the evidence: `demonstrates` or `shows` for direct
  evidence, `indicates` for a supported interpretation, and `suggests` or
  `is consistent with` for a weaker inference.
- Replace a vague `such` ("such systems", "such an approach") with the noun it
  refers to. `such as` before a list of examples is fine.
- Reserve `significant` for the outcome of a stated statistical test.
  Otherwise give the magnitude or use a plain word such as `large`.
- Write that one method `outperforms` another only when the paired difference
  lies outside its uncertainty, for example when the paired confidence interval
  excludes zero. Otherwise report both values and say that the methods perform
  comparably.
- Cut filler such as "it is worth noting that". Replace "plays a crucial role
  in" with the role when the role is known. An opening sentence that names the
  applications, as in "Spray cooling plays a critical role in the thermal
  management of lasers and power electronics", is complete as written.
- Name the measured quantity, method, or decision instead of an embedded
  question after a verb: "measures the pressure drop" rather than "examines how
  the pressure drop changes".

### Proposals

- In a multi-institution proposal, name the group or institution that did the
  work instead of writing "our lab" or "our group".
- Give a section a short general heading and discuss its parts in the
  paragraphs. Avoid a heading that lists three or more parallel items.
- Make a project acronym a short, pronounceable word that does not join unlike
  items.
- When a section has a fixed length, such as a one-page project summary, use
  the allowance to state the intellectual merit and broader impacts in full.

### Responses to reviewers

- Quote and number every comment, and answer each one.
- Point every stated change to its location in the revised manuscript, and
  confirm that the location changed.
- Keep a correct original statement and explain it respectfully. Do not concede
  a point to appear cooperative.
- Add a citation that a reviewer suggests only when it supports the
  manuscript's argument.
- Do not make a claim in the response that the revised manuscript does not
  contain.
- Check that a change made for one reviewer did not undo a change another
  reviewer requested.
- Before sending, recheck that the abstract and conclusions still match the
  revised results, and that every number, figure number, and table number in
  the response matches the revised manuscript.
- Keep the tone factual, neither defensive nor flattering.

### Output and files

- Produce manuscripts as LaTeX that compiles on Overleaf, using the
  publisher's class, for example `elsarticle` for Elsevier, the ASME journal
  template, or `IEEEtran` for IEEE. Produce Word when the venue or a coauthor
  requires it, and state the format before writing a long document.
- Keep references in BibTeX with one entry per work and the DOI when one
  exists. Add an entry only after verifying it against the source; never
  construct one from memory.
- When packaging files for upload to Overleaf or a shared folder, include every
  file of each subfolder in the package. Replacing a folder deletes any file the
  package omits.
- Change the user's files only when the request asks for edits. When the user
  asks a question, answer it and propose wording without editing. Write
  revisions to a new or marked copy, and before regenerating a document from
  its source, ask whether anyone has edited the generated file directly.
- Before submission, check the venue's policy on AI-assisted writing and
  prepare any disclosure it requires.
