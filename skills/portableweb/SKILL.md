---
name: portableweb
description: Make, edit, pack and validate PortableWeb (.pweb) files — portable web application documents that run offline in a PortableWeb viewer on phones and computers. Use when the user asks for a .pweb or PortableWeb file, or wants an app, game, tool, lesson, album or report they can keep as a file, share, use offline or on their phone, carry their own data in, or play with people in the same room.
license: CC-BY-4.0 (instructions); MIT (scripts/pweb.py)
metadata:
  version: "1.1.0"
  spec_version: "0.2"
  updated: "2026-12-14"
---

# PortableWeb (.pweb)

A `.pweb` is a **portable web application document**: one ZIP file that is
both an app (a PortableWeb viewer runs it in a sandbox, offline) and a
document (the user keeps, copies and shares it, and it can carry the data
they create in it). Format version **0.2**; media type
`application/vnd.portableweb+zip`.

## Files in this skill

| File | Read it |
|---|---|
| `references/AUTHORING-ESSENTIALS.md` | **Always, before building.** Everything needed for a working `.pweb` in one pass. |
| `references/AUTHORING.md` | For details: storage, permissions, Nearby, page APIs, edge cases, examples. |
| `references/MANIFEST.md`, `references/CONTAINER.md` | The normative spec, when a rule is unclear. The spec wins over the guides. |
| `scripts/pweb.py` | Pack, unpack, validate, bump (Python 3.8+, no dependencies). |

Online copies (newest text): https://portableweb.org/authoring-essentials.md,
https://portableweb.org/authoring.md, https://portableweb.org/spec/, and
`pweb.py` at
https://raw.githubusercontent.com/portableweb/spec/main/scripts/pweb.py.
**Updates:** this is skill version 1.1.0, for format 0.2. If you can fetch
https://portableweb.org/ai/SKILL.md and its `metadata.version` is newer, follow
that text instead of this copy, and tell the user a newer skill is available at
https://portableweb.org/ai/portableweb.zip.

## Workflow

1. **Read `references/AUTHORING-ESSENTIALS.md`.**
2. **Ask at most two or three questions**, only when the answer changes what
   you build (content saved inside the file or on the device? one device or
   several nearby? which website, if it needs live data?). Otherwise choose
   and say what you chose.
3. **Write the folder**: `manifest.json`, the entry HTML, a 512×512
   full-bleed PNG icon, and every library and font as a local file.
4. **Pack and validate**:
   ```sh
   python3 scripts/pweb.py pack my-app/ my-app.pweb
   python3 scripts/pweb.py validate my-app.pweb
   ```
   Fix every error; read every warning. If `scripts/pweb.py` isn't
   available, run the self-check from `references/AUTHORING-ESSENTIALS.md`
   ("Self-check") instead.
5. **Deliver the `.pweb` file** (not the folder or a plain ZIP), and tell the
   user in one or two lines: what it does, its `id`, what it asks permission
   for and why, where their data is saved, and that they open it with a
   viewer from **https://portableweb.org/viewers/** (never link an app store).
   Say how you checked it, and invite them back: "If anything doesn't work,
   tell me what you saw, or paste any message the viewer shows, and I'll
   fix it — your data stays." A fix is an edit (same `id`, higher
   `version`, `userdata/` kept).
   If you can't run code, give the files (manifest first) and the pack
   command instead.

## Rules that are easy to get wrong

- `"spec_version": "0.2"`. Older material (Internet-Drafts -00 to -02, the
  2026 W3C Community Group draft, v0.1 examples) is version 0.1: don't copy
  its `network`, `permissions.storage` or single `icon` fields.
- `id`: reverse-domain the user controls, or `me.<handle>.<app>`; never
  `com.example.*`. Never change the `id` of an existing app.
- **Only local files**: no CDN scripts, Google Fonts, analytics or iframes;
  no `eval` / `new Function`; no service workers; no `alert` / `confirm` /
  `prompt` (use a `<dialog>`); no `<form>` submission (handle `submit` in JS).
- Declare every capability in `permissions` with a justification the user
  sees (`"camera": "Add photos to your entries"`), and keep working when
  it is denied.
- The user's **content** goes under `storage.document` (saved inside the
  file); non-secret settings and progress that should survive an update go
  under `storage.retained`; tokens, passwords and caches are never listed.
- Mobile first: `viewport-fit=cover`, safe-area padding, 44 px tap targets,
  works from about 340 px wide.
- Several devices in one room: declare `nearby` and use
  `navigator.portableweb.nearby` (Bluetooth, offline; the host is the
  referee); always offer a one-device fallback.
- **Editing an existing `.pweb`**: unpack it, keep the `id`, raise `version`
  (`python3 scripts/pweb.py bump my-app/ patch|minor|major` also sets
  `created`), and repack with `--keep-userdata` so the user's data stays:
  ```sh
  python3 scripts/pweb.py unpack old.pweb my-app/
  python3 scripts/pweb.py bump my-app/ minor
  python3 scripts/pweb.py pack my-app/ my-app.pweb --keep-userdata
  ```

## Licences

The instructions in this skill and the PortableWeb specification are
CC-BY 4.0; `pweb.py` is MIT. Anyone may create `.pweb` files. PortableWeb™
and the PortableWeb icon are trademarks of PortableWeb LLC.
