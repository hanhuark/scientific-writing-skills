# Installation and updates

The public project is **Scientific Writing Skills**. Its plugin and coordinator
skill are named `scientific-writing`. The Claude marketplace identifier is
`ned3-scientific-writing`. For an installation from before version 0.4.0,
follow the [migration guide](MIGRATION.md) before using the new commands.

## Claude Code: marketplace install

Run these commands inside Claude Code:

```text
/plugin marketplace add hanhuark/scientific-writing-skills
/plugin install scientific-writing@ned3-scientific-writing
```

Start a new session or run `/reload-plugins`, then try:

```text
/scientific-writing:polish Polish the paragraph below. Preserve all numbers, units, citations, and evidence limits. Return a revised paragraph and unresolved author decisions.
```

Paste your paragraph after the instruction. A fully qualified command avoids
collisions with another plugin's command names.

Update from your terminal:

```sh
claude plugin update scientific-writing@ned3-scientific-writing
```

Avoid loading a second copy through `--plugin-dir` or your personal skills
directory while using the marketplace installation.

## Claude Code: local development

With Git and Claude Code available in your terminal:

```sh
git clone https://github.com/hanhuark/scientific-writing-skills.git
cd scientific-writing-skills
claude --plugin-dir .
```

To validate the plugin and marketplace from the repository root:

```sh
claude plugin validate .claude-plugin/plugin.json
claude plugin validate .claude-plugin/marketplace.json
```

These commands check package structure; they do not establish scientific
correctness or evaluate the quality of a model's writing.

## Codex and other Agent Skills clients: skills-only install

With Node.js/npm available, the Skills CLI can discover and install this
repository's five skills:

```sh
npx skills add hanhuark/scientific-writing-skills --list
npx skills add hanhuark/scientific-writing-skills
```

Choose your host in the installer. This installs `SKILL.md` packages and their
supporting files. It does **not** install the Claude plugin commands in
`commands/`. Invoke the coordinator by name instead:

```text
Use scientific-writing in polishing mode on the paragraph below.
Preserve numbers, units, citations, and evidence limits. Return a revised
paragraph and unresolved author decisions.
```

For an existing Skills CLI installation, use `npx skills check` to check for
updates and `npx skills update` to update installed skills. The CLI may update
other skills installed through it as well.

The repository also includes a [Codex plugin manifest](../.codex-plugin/plugin.json)
for hosts that accept repository plugins. A repository manifest or this Claude
marketplace does not imply a listing in the OpenAI or Anthropic public directory.

## Requirements and boundaries

For Antigravity and Cursor workspace discovery, or a MorphMind specialist
upload, see [host integrations](HARNESS_COMPATIBILITY.md). Those routes use
skill names or an uploaded profile rather than Claude plugin commands.

- Use a host that can read local skill references. Python helpers require
  Python 3.10 or later; document-specific dependencies vary by helper and host.
- DOCX, PDF, and LaTeX production depends on the host's document tools and
  installed dependencies. A skills-only installation does not supply those tools.
- Source verification requires access to the actual cited source. An unavailable
  source remains unresolved.
- Model service access, subscriptions, and fees are separate from this MIT-licensed
  package. No API key is bundled with it.
- Inspect the scripts before running them. Protect unpublished and restricted
  material according to your institution's rules and the selected host's data policy.

## Existing installations

Version 0.4.0 changes the plugin identifier, coordinator folder, and command
names. An ordinary update of the previous plugin identifier is insufficient.
See the [migration guide](MIGRATION.md) for plugin replacement, skills-only
installations, local clones, and the complete command mapping.

## Maintainer references

- [Claude marketplace creation](https://code.claude.com/docs/en/plugins/create-marketplace)
- [Claude marketplace schema and source paths](https://code.claude.com/docs/en/plugins/marketplace-reference)
- [Skills CLI](https://github.com/vercel-labs/skills)
- [OpenAI plugin submission](https://developers.openai.com/plugins/deploy/submission)

Official directory submission is separate from publishing this repository.
