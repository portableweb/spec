# PortableWeb skill for AI tools

[`portableweb/`](portableweb/) is an [Agent Skill](https://agentskills.io/): a
folder with a `SKILL.md` that teaches an AI assistant to make, edit, pack and
validate PortableWeb (`.pweb`) files. It works in any tool that reads Agent
Skills (Claude, ChatGPT, Grok, Codex, Claude Code and others).

```text
portableweb/
├── SKILL.md                          when to use it, the steps, the rules
├── references/
│   ├── AUTHORING-ESSENTIALS.md       the short guide (read first)
│   ├── AUTHORING.md                  the full guide
│   ├── MANIFEST.md                   the manifest spec (normative)
│   └── CONTAINER.md                  the container spec (normative)
└── scripts/
    └── pweb.py                       pack, unpack, validate, bump
```

## Install

- **As a zip** (Claude, ChatGPT, Grok and other apps that take a skill
  upload): download
  [portableweb.org/ai/portableweb.zip](https://portableweb.org/ai/portableweb.zip)
  and add it in your assistant's skills settings.
- **As a folder** (Claude Code, Codex, Grok Build and other coding agents):
  copy `portableweb/` into your agent's skills folder, for example
  `~/.claude/skills/portableweb/`.

Then ask for what you want and say you want it as a `.pweb`. To open the
file, get a PortableWeb viewer at
**[portableweb.org/viewers](https://portableweb.org/viewers/)**.

## Source

This folder is generated from the specification and guides in
[`spec/`](../spec/) and [`scripts/pweb.py`](../scripts/pweb.py); don't edit it
here. Without the skill, an assistant can read the same material directly:
[portableweb.org/llms.txt](https://portableweb.org/llms.txt) and
[portableweb.org/llms-full.txt](https://portableweb.org/llms-full.txt).

The instructions and the specification are CC-BY 4.0; `pweb.py` is MIT.
PortableWeb™ and the PortableWeb icon are trademarks of PortableWeb LLC.
