---
description: Read a document from two outside seats, a professional reviewer with the technical background but no knowledge of how the manuscript was developed, and a layman reviewer with no technical background who needs the impact to be clear. Reports what each seat cannot follow, and fixes it on request.
---

# Reader-Perspective Review

Use `scientific-writing` and read
`references/reader-perspective-review.md`. Both seats run; they catch different
defects, and a passage can clear one and fail the other.

Argument: the document, or the section of it, to review. With no argument,
review the whole document.

This command does not ask the mode question. Reporting runs by default. Apply
the fixes when the author asks for them, or when the command is invoked as part
of polishing mode.

1. Select and load the author style through
   `references/writing-preferences-and-checks.md`. NED3 preferences apply on request
   and to work authored or supervised by Han Hu even without a private corpus. Say which
   style is active and verify any proposed wording against it.
2. **Professional seat.** Read the whole document as a journal reviewer or
   panelist who has the technical background but has never seen the dataset,
   the scripts, the internal file names, or an earlier draft. List every
   sentence that cannot be read from the document alone, each with the question
   the reviewer would ask. Look for internal quantities left in the prose,
   terms the paper runs on but never defines, inputs reported but never used,
   counts that do not reconcile, claims whose scope is invisible, and
   leftover answers to internal objections.
3. **Layman seat.** Read the title, the opening of the abstract, and the close
   of the conclusion as a sponsor, legislator, program officer, or neighbour.
   Answer three questions explicitly: what is the work for, why is it hard, and
   what difference does it make. Record which of the three beats is missing or
   out of order.
4. Report the two seats separately. The professional seat's repairs are usually
   removals; the layman seat's are usually additions at the opening.
5. When fixing, go lowest-risk first: cut what is reported but never used,
   replace internal quantities with the physical fact they encode, define the
   load-bearing terms, then rebuild the opening to the three beats. Re-read the
   opening in the layman seat afterwards, since a rebuild for beat 1 routinely
   loses beat 3.
6. Run the claim and evidence pass over every sentence touched. A clarity edit
   may not strengthen a claim, change a number, or drop a limitation that
   bounds a claim.

Expected output:

- professional seat: the failing sentences, each with the reviewer's question
- layman seat: the three answers, and the missing or misordered beat
- the fixes applied, if any, and the claims checked after them
- anything needing an author decision, left alone and named
