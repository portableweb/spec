<div align="center">

<img src="https://portableweb.org/flow.svg" alt="The PortableWeb loop: you ask an AI to build interactive web content, it is generated, you pack it as a single .pweb file, and it runs everywhere — phone, Mac, PC, or shared with a friend." width="100%" />

<br /><br />

# PortableWeb — Specification

**The format spec for `.pweb`: one self-contained file for interactive content built with web technology — runs on any device, fully offline.**

> **Current format version: 0.2 (draft, 2026-12-12).** New bundles declare `"spec_version": "0.2"`. Internet-Draft -03 describes 0.2. Internet-Drafts -00 to -02 and the 2026 W3C Community Group draft describe version 0.1 — don't build from those. **AI tools:** read [portableweb.org/authoring-essentials.md](https://portableweb.org/authoring-essentials.md) (also [spec/AUTHORING-ESSENTIALS.md](spec/AUTHORING-ESSENTIALS.md)), or install the [PortableWeb skill](skills/).

The specification is published at **[portableweb.org/spec/](https://portableweb.org/spec/)**. This repository carries the same text as Markdown, the IETF Internet-Draft sources, examples and the `pweb.py` tool.

[![Website](https://img.shields.io/badge/portableweb.org-0b0b15?style=flat-square&labelColor=0b0b15&color=7c3aed)](https://portableweb.org)
[![Spec](https://img.shields.io/badge/spec-v0.2%20draft-9f67f5?style=flat-square)](https://portableweb.org/spec/)
[![IETF Internet-Draft](https://img.shields.io/badge/IETF-Internet--Draft-20d6d2?style=flat-square&labelColor=333)](https://datatracker.ietf.org/doc/draft-selvaraj-portableweb-format/)
[![W3C Community Group](https://img.shields.io/badge/W3C-Community%20Group-005a9c?style=flat-square)](https://www.w3.org/community/portableweb/)
[![Spec License](https://img.shields.io/badge/spec-CC--BY%204.0-444?style=flat-square)](https://creativecommons.org/licenses/by/4.0/)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25111986-1682D4?style=flat-square)](https://doi.org/10.5281/zenodo.25111986)
[![Tools License](https://img.shields.io/badge/tools-MIT-444?style=flat-square)](LICENSE)

</div>

---

## What is PortableWeb?

Anyone can now create an **application** by describing it to an AI in plain language. Documents, spreadsheets and presentations have had their file formats for decades; applications made this way have none. **PortableWeb is that format.**

A `.pweb` file is a **portable web application document**: one file that is both an application and a document. It packages the HTML, CSS, JavaScript and media of an interactive experience; it runs offline in a PortableWeb viewer, sandboxed; and it is kept, copied, shared and archived like a document — with its user's data inside.

The format is **content-model agnostic**: a game, a journal, a lesson, a presentation, a field tool, a report or a simulation are all bundles.

## The format at a glance

|                         |                                                                            |
| ----------------------- | -------------------------------------------------------------------------- |
| **File extension**      | `.pweb`                                                                    |
| **Media type**          | `application/vnd.portableweb+zip` (IANA-registered)                        |
| **Container**           | ZIP (with a `mimetype` entry as the first, uncompressed file — as in EPUB) |
| **Required inside**     | `mimetype`, `manifest.json`, and an HTML entry file                        |
| **User data**           | Declared keys saved inside the file, under `userdata/`                     |
| **Permissions**         | Declared in the manifest; everything else denied                           |
| **Page APIs**           | Standard web APIs, plus `navigator.portableweb` (`app`, `viewer`, `nearby`) |

## Documents

| Document | Status | What it is |
| --- | --- | --- |
| [CONTAINER.md](spec/CONTAINER.md) · [web](https://portableweb.org/spec/CONTAINER.md) | Draft 0.2 | The file: ZIP layout, `mimetype`, validation, the user-data region and saved changes. |
| [MANIFEST.md](spec/MANIFEST.md) · [web](https://portableweb.org/spec/MANIFEST.md) | Draft 0.2 | `manifest.json`: fields, storage declaration, permissions, page interface. |
| [AUTHORING-ESSENTIALS.md](spec/AUTHORING-ESSENTIALS.md) · [web](https://portableweb.org/authoring-essentials.md) | Informative | Everything needed to build a working `.pweb` in one pass — **start here if you are an AI tool**. |
| [AUTHORING.md](spec/AUTHORING.md) · [web](https://portableweb.org/authoring.md) | Informative | The full guide for AI tools and developers: sandbox, permissions, storage, phones, nearby, editing, packing, checklist. |
| [Readable summary](https://portableweb.org/spec/) | — | The spec as one web page. |
| [skills/portableweb](skills/) · [zip](https://portableweb.org/ai/portableweb.zip) | Informative | An Agent Skill for AI tools: the guides, the spec and `pweb.py` in one installable folder. |

The website and this repository carry the same text; where they ever differ, [portableweb.org/spec/](https://portableweb.org/spec/) is current.

**Cite this version:** Selvaraj, O. *Portable Web Content Format (PortableWeb): Container and Manifest for Portable Web Application Documents*, version 0.2 (draft), 2026-12-12. Zenodo. [doi:10.5281/zenodo.25111986](https://doi.org/10.5281/zenodo.25111986)

## Make a `.pweb`

```bash
python3 scripts/pweb.py pack my-app/ my-app.pweb      # validates, then packs
python3 scripts/pweb.py validate my-app.pweb          # errors and warnings
python3 scripts/pweb.py bump my-app/ minor            # raise version, date it
```

[`scripts/pweb.py`](scripts/pweb.py) is one Python file with no dependencies (raw: `https://raw.githubusercontent.com/portableweb/spec/main/scripts/pweb.py`). To open a `.pweb`, get a viewer at **[portableweb.org/viewers](https://portableweb.org/viewers/)**.

## Repository layout

```text
.
├── spec/         The specification (same text as portableweb.org/spec/)
│   ├── CONTAINER.md
│   ├── MANIFEST.md
│   ├── AUTHORING-ESSENTIALS.md
│   └── AUTHORING.md
├── ietf/         IETF Internet-Draft sources (kramdown-rfc), frozen per revision
├── examples/     Reference bundles
├── skills/       The PortableWeb Agent Skill for AI tools (generated from spec/ and scripts/)
├── scripts/
│   ├── pweb.py           Pack, unpack, validate, hash, bump
│   └── build-pweb.sh     Packs a folder into a .pweb (shell)
└── LICENSE       MIT for the tools and examples; the spec is CC-BY 4.0
```

## Standards, built in the open

- 🌐 **[W3C Community Group](https://www.w3.org/community/portableweb/)** — *Portable Web Content Format CG*. Anyone may join; W3C membership is not required.
- 📜 **[IETF Internet-Draft](https://datatracker.ietf.org/doc/draft-selvaraj-portableweb-format/)** — `draft-selvaraj-portableweb-format` (revision -03 describes version 0.2).

## Contributing

The format is still in **draft**, which is when feedback shapes it most. **Open an issue** with questions, ambiguities or proposals, build a `.pweb` and share it, or [join the W3C CG](https://www.w3.org/community/portableweb/join).

## History

- **2026-05** — PortableWeb and the `.pweb` format created by **Omprakash Selvaraj**.
- **2026-11-25** — The term **Portable Web Application Document** (*application document*), for a single file that is both an application and a document, coined by **Omprakash Selvaraj**.

## License

- **Specification text** (`spec/`) — [CC-BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- **Tools and examples** in this repository — [MIT](LICENSE).
- **Trademarks** — PortableWeb™ and the PortableWeb icon are trademarks of PortableWeb LLC.
- **Patents** — patent applications pending (U.S. Application No. 64/217,371). The CC BY 4.0 licence covers the specification text, not patents.
- Details: [portableweb.org/legal/](https://portableweb.org/legal/)

<div align="center">
<br />
<sub><a href="https://portableweb.org">portableweb.org</a> · <a href="https://portableweb.org/spec/">Specification</a> · <a href="https://www.w3.org/community/portableweb/">W3C CG</a> · <a href="https://datatracker.ietf.org/doc/draft-selvaraj-portableweb-format/">IETF Draft</a></sub>
</div>
