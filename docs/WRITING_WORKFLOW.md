# Which Writing Files Are Used

An installed Markdown file supplies guidance when the agent reads it. Linking
a reference does not load its contents automatically. The required route below
describes the intended workflow. The agent's file-read history and verification
note are evidence of what happened in a particular run.

## Decide scope before editing

A review-only request returns findings. Proofreading and corrections confined to
specific defects use [minimal correction](../skills/scientific-writing/references/correction-scope.md).
Keep the accepted research design and the remaining intake budget. Use the
[claim verifier](../skills/claim-source-verification/SKILL.md) when the task is
to establish source support. Compare the delivered artifact with the original.

## Manuscript editing route

Start with `skills/scientific-writing/SKILL.md`. In a host using the repository's
`.agents/skills/` adapters, the adapter first points to that canonical file.
For mechanical-engineering work, an installed domain coordinator supplies the
scientific-validity checks and selects this writing workflow.

All references below are in `skills/scientific-writing/references/`.

| When | Required files |
| --- | --- |
| Before wording | `writing-preferences-and-checks.md`, `manuscript-intake-and-defaults.md`, `reader-first-technical-style.md` |
| Han Hu authored or supervised work, or explicit style matching | `han-hu-research-style.md` in full, even without a private corpus |
| Authorized private exemplars available | `han-hu-style-calibration-protocol.md` and selected genre-matched exemplars |
| Manuscript or section | `paper-writing-style.md` |
| Polishing | `polishing-mode.md` |
| Revising | `revising-mode.md`, `author-guided-ai-writing.md`, `author-interview-question-bank.md`, followed by the polishing style checks |
| Final prose review | `anti-formulaic-writing.md`, `reader-perspective-review.md`, and the shared preference checklist |
| Substantial revision | A fresh reviewer compares the source, revision, and applicable preferences, then verifies supported corrections when independent review is available |

Literature, proposals, reviewer responses, figures, and released artifacts add
their topic references through the coordinator's table. The four specialist
skills also require the shared preference procedure when invoked directly.
Unrelated topic references stay unloaded. Document-format skills handle file
editing, compilation, and rendering when applicable.

## Gaps corrected in 0.5.1

- The coordinator and two commands had tied public Han Hu preferences to the
  private-corpus environment variable. The public style reference itself had
  always specified authored or supervised work, including without a corpus.
- Direct specialist routes did not consistently select the author profile or
  verify replacement wording against it.
- The mode references were listed without an explicit required-read instruction.
  Older adaptive intake instructions also conflicted with mode selection.
- The final procedure did not require a compact account of actual reads and
  completed checks across every writing entry point. Aggregate prose metrics
  could not detect all of the author's structural preferences.

These findings do not reconstruct previous model runs. In particular, a
configured corpus variable does not prove that its reference was read or that
the resulting prose was checked. Packaging tests verify installation and links.
They do not measure writing quality or compliance in a model-generated revision.

## A request that makes a run reviewable

```text
Use scientific-writing in polishing mode on this manuscript.
Apply the Han Hu profile for work I author or supervise.
Preserve technical content and create a new revision.
Before wording, read the applicable preferences fully and record a task-local
checklist. After the last edit, complete writing-preferences-and-checks.md.
Return the revised file with the active profile, files actually read,
final checks performed, exceptions, and checks that could not run.
Keep the audit and all manuscript material private with this project.
```

The helper `audit_technical_writing.py` screens punctuation, broad terms,
sentence statistics, and some structural candidates. `--genre abstract` and
`--genre conclusion` add closing-sentence candidates. The repository command
and installed skill use the same canonical helper. It always needs contextual
review and does not return a compliance verdict. A meaningful behavioral
evaluation must also inspect revisions produced by the target model in the
target host. Synthetic fixtures can be shared publicly. Private manuscripts
and corpus excerpts remain outside this repository.
