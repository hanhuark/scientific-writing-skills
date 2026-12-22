# Migrate to scientific-writing (0.4.0)

**Breaking change for existing installations:** the plugin and coordinator
skill are now `scientific-writing`. The command names use the
`/scientific-writing:` namespace. There are no legacy command aliases or
automatic plugin-rename rules in the marketplace.

The repository remains `hanhuark/scientific-writing-skills`, and the marketplace
remains `ned3-scientific-writing`. In the 0.4.0 interface migration, the two
writing modes, scientific guidance, four specialist skill names, and private
`HAN_HU_STYLE_CORPUS` configuration retained their behavior. Version 0.5.1
subsequently made public author preferences independent of private corpus
availability. See [the current writing workflow](WRITING_WORKFLOW.md).

## Claude Code marketplace users

Back up local customizations before replacing an installed plugin. Run these
commands in your terminal, using the same scope as your existing installation
(`user` below; use `project` or `local` when appropriate):

```sh
claude plugin uninstall technical-research-writing@ned3-scientific-writing --scope user --keep-data
claude plugin marketplace update ned3-scientific-writing
claude plugin install scientific-writing@ned3-scientific-writing --scope user
claude plugin list
```

Then start a new session or run `/reload-plugins`. Confirm that
`scientific-writing@ned3-scientific-writing` is enabled and the former plugin
is absent. Try `/scientific-writing:polish` with a public or synthetic paragraph.

If the old plugin was installed in more than one scope, remove each old
installation. If it is controlled by your organization's managed settings,
ask the administrator to replace that identifier there.

`--keep-data` preserves the former plugin's persistent data directory. It does
not copy that data into the new plugin; this package does not require a data migration.

This is a replacement, not an update under the old name. Update any project
settings or scripts that reference the old installation ID; for example,
an `enabledPlugins` entry changes from
`technical-research-writing@ned3-scientific-writing` to
`scientific-writing@ned3-scientific-writing`. Preserve unrelated configuration.

## Skills-only installations (including Codex)

The coordinator folder changes from `skills/technical-research-writing/` to
`skills/scientific-writing/`. Its invocation changes from
`$technical-research-writing` to `$scientific-writing`.

For a project installation made through the Skills CLI, run from that project:

```sh
npx skills remove technical-research-writing
npx skills add hanhuark/scientific-writing-skills --agent codex
npx skills list --agent codex
```

Install all six skills so their cross-skill references are refreshed together.
For another host, replace `codex` with its Skills CLI agent identifier. If the
old installation was global, add `--global` to all three commands. Review the
installer's selected skills and destination before accepting changes.

Use the removal command without an agent filter: the coordinator can live in
the shared `.agents/skills/` directory. In the Skills CLI 1.10.1 Windows test,
agent-filtered removal reported success but left that shared copy discoverable;
unfiltered removal removed it. Check that the final list contains only the six
current skills and that the old coordinator's `SKILL.md` is absent from the
installation you are migrating.

For manually copied skills, back up local customizations, replace the installed
six-skill set from this repository, and remove the obsolete coordinator copy
from the actual installation location. Do not leave both coordinators enabled.
Keep private corpora outside the installed package.

Claude plugin slash commands are not part of a skills-only installation. In
Codex, invoke `$scientific-writing` or ask for `scientific-writing` by name
and specify polishing or revising mode.

## Local clones and --plugin-dir users

Commit or otherwise preserve local changes first, then update the clone using
your normal Git workflow:

```sh
git remote set-url origin https://github.com/hanhuark/scientific-writing-skills.git
git pull --ff-only
claude --plugin-dir .
```

If you load the repository through a personal skills-directory plugin, update
that clone and restart the host. Its outer directory can retain its local name;
the manifest controls the plugin identifier. Do not load it alongside a second
marketplace copy.

## Complete command mapping

The old column shows the former command basename. Old fully qualified commands
also used the `technical-research-writing:` namespace. Replace both the old
namespace and basename with the complete command in the new column.

| Previous command | New command |
| --- | --- |
| `/trw-polish` | `/scientific-writing:polish` |
| `/trw-revise` | `/scientific-writing:revise` |
| `/me-improve-manuscript` | `/scientific-writing:improve-manuscript` |
| `/me-author-guided-writing` | `/scientific-writing:author-guided-writing` |
| `/me-write-section` | `/scientific-writing:write-section` |
| `/me-figure-discussion` | `/scientific-writing:figure-discussion` |
| `/me-lit-review` | `/scientific-writing:literature-review` |
| `/me-lit-matrix` | `/scientific-writing:literature-matrix` |
| `/me-proposal` | `/scientific-writing:proposal` |
| `/me-proposal-aims` | `/scientific-writing:proposal-aims` |
| `/trw-progress-report` | `/scientific-writing:progress-report` |
| `/trw-reader-review` | `/scientific-writing:reader-review` |
| `/reviewer-author-loop` | `/scientific-writing:reviewer-loop` |
| `/trw-han-hu-draft` | `/scientific-writing:ned3-draft` |
| `/trw-han-hu-revise` | `/scientific-writing:ned3-polish` |

The reviewer command has a distinct basename from the `reviewer-author-loop`
specialist skill to avoid an invocation-name collision. The profile is now called **NED3**.

- Use `/scientific-writing:ned3-revise` for an interactive interview about existing prose.
- `/scientific-writing:ned3-draft` starts a new section with an author interview.
- `/scientific-writing:ned3-polish` edits without an interview.
- The former `/scientific-writing:han-hu-draft` and `/scientific-writing:han-hu-revise` aliases retain their draft and polish behavior respectively.

Use `NED3_STYLE_CORPUS` for optional, authorized exemplars. The old
`HAN_HU_STYLE_CORPUS` remains a fallback when the new variable is unset.
No corpus is needed for the public NED3 preferences.

Update saved prompts, project instructions, bookmarks to coordinator files,
and companion workflows using this table. The old coordinator path is absent
from version 0.4.0; a historical GitHub link may require selecting an older commit.

## Verify your migration

- Plugin listing shows only the intended new installation.
- Skills-only discovery lists `scientific-writing` and the four specialist skills.
- No saved workflow invokes an old command or uses the old coordinator path.
- Existing private corpus paths and environment variables still point to your
  authorized local material; the migration does not require uploading it.

See [installation](INSTALLATION.md) for new installs and
[validation](VALIDATION.md) for checks performed on the package.
