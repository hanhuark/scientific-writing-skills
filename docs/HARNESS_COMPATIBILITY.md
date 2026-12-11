# Use the suite in another host

The five packages in [skills/](../skills/) contain the maintained writing
guidance. Workspace adapters point to those packages. The MorphMind file is a
compact, self-contained profile for a specialist that accepts uploaded instructions.

## Available integration paths

| Host | Entry point | Installation |
| --- | --- | --- |
| Codex | Five canonical skills or the Codex plugin manifest | Follow [installation](INSTALLATION.md) |
| Claude Code | Claude marketplace plugin | Follow [installation](INSTALLATION.md) |
| Google Antigravity | Five entries in `.agents/skills/` | Clone the repository and open it as a workspace |
| Cursor | The same `.agents/skills/` entries | Clone the repository and open it in Agent mode |
| MorphMind | [Scientific Writing specialist profile](../integrations/morphmind/SCIENTIFIC_WRITING_SKILL.md) | Prepared file for accounts offering specialist skill-file upload |

The adapters and profile have been checked locally. Native Antigravity, Cursor,
and MorphMind model runs have not been evaluated. Available document tools,
network access, subscriptions, and model behavior depend on the host.

## Antigravity and Cursor

Open this repository as the workspace and ask for `scientific-writing` in
polishing or revising mode. For example:

```text
Use scientific-writing in polishing mode on the supplied paragraph.
Preserve the numerical findings and return the revision with review notes.
```

The shared `.agents/skills/` directory is documented by both hosts. We use one
set of discovery entries to avoid maintaining duplicate copies in `.cursor/skills/`.
The entries require the canonical `skills/` directory to remain available.

For a separate research project, install the **complete five canonical folders**
into that project's `.agents/skills/`. Cursor also documents `.cursor/skills/`.
Keep the five folders together because the writing skills reference one another.
Do not copy only the thin workspace adapters.

For a user-level installation, copy the complete folders to the host's documented
location. Antigravity currently uses `~/.gemini/config/skills/`; Cursor documents
`~/.cursor/skills/` and `~/.agents/skills/`. Back up local customizations before
replacing an installed suite. Avoid loading both a project and user copy if the
host shows duplicate entries.

Claude's `/scientific-writing:polish` and other plugin commands are specific to
the Claude plugin. Other hosts should invoke the coordinator skill by name.

## MorphMind

Download [SCIENTIFIC_WRITING_SKILL.md](../integrations/morphmind/SCIENTIFIC_WRITING_SKILL.md)
and use the intended specialist's skill-file upload when available in your
account. The current public documentation confirms community search and Add.
The earlier FAQ's upload instructions could not be reverified, so file upload
and community indexing of this repository remain unverified in a live account.

The file covers mode selection, prose revision, evidence limits, and author
decisions without local file dependencies. It omits the complete reference
library, templates, and Python helpers. Re-upload it when choosing to adopt
an updated version. Supply only project material authorized for that platform.

## Maintenance

After changing a canonical name or description, run:

```sh
python scripts/sync_harness_adapters.py
python scripts/sync_harness_adapters.py --check
python -m unittest discover -s tests -v
```

The check reports obsolete entries for manual review. It never deletes them.
The MorphMind profile is maintained separately as a compact adaptation.

## Documentation checked

- [Antigravity skill directories and invocation](https://antigravity.google/docs/skills/)
- [Cursor skill directories](https://cursor.com/docs/context/skills)
- [MorphMind specialist skills](https://doc.morphmind.ai/learn/specialist-skills/)

Paths and platform capabilities can change. Check the linked documentation
when an installed host does not discover the suite.
