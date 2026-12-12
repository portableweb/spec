![The PortableWeb loop: you ask an AI to build interactive web content, it is generated, you pack it as a single .pweb file, and it runs everywhere — phone, Mac, PC, or shared with a friend.](https://portableweb.org/flow.svg)

# PortableWeb Manifest Schema

**Version:** 0.2 (Draft)
**Status:** Pre-release. Breaking changes may occur until v1.0.
**Date:** 2026-11-11
**Editor:** Omprakash Selvaraj
**Canonical URL:** <https://portableweb.org/spec/MANIFEST.md> (this is the maintained copy; readable page: <https://portableweb.org/spec/>)  
**Archive:** [Zenodo record 20618881](https://zenodo.org/records/20618881)
**IETF Internet-Draft:** [draft-selvaraj-portableweb-format](https://datatracker.ietf.org/doc/draft-selvaraj-portableweb-format/) (currently describes version 0.1)

---

*This document defines the manifest schema for the Portable Web Content Format (PortableWeb). For the container format, see `CONTAINER.md`.*

---

## 1. Overview

Every PortableWeb bundle contains a `manifest.json` file at its archive root.
The manifest is the bundle's metadata: it identifies the package, declares
its entry point, declares its storage model and requested capabilities, and
carries rights and authorship information.

Where a manifest field has an equivalent in the
[Web Application Manifest](https://www.w3.org/TR/appmanifest/), this
specification reuses the established semantics rather than inventing
incompatible ones. The manifest declares the bundle's *maximum capability
request*; a declaration is a request, never a grant (§7).

This document defines the manifest schema for format version 0.2.

## 2. Format

The manifest **MUST** be a valid JSON document encoded as UTF-8 without a
byte order mark. The top-level value **MUST** be an object.

## 3. Required fields

| Field | Type | Description |
|---|---|---|
| `spec_version` | string | The PortableWeb format version this bundle targets. Format: `"MAJOR.MINOR"`. For bundles conforming to this document, the value is `"0.2"`. |
| `id` | string | The **package identifier**: a globally unique identifier in reverse-domain form (e.g. `"org.example.my-bundle"`). Lowercase, alphanumeric, dots, and hyphens only. Identifies the package and its update lineage. It is **not** a runtime origin, **not** a storage key on its own, and **not** proof of authorship (see §4.1). |
| `version` | string | The bundle's own version, following [Semantic Versioning 2.0](https://semver.org/) (e.g. `"1.0.0"`). |
| `title` | string | A human-readable title for the bundle (equivalent to Web Application Manifest `name`). Max 200 characters. |
| `entry` | string | The path within the bundle to the HTML file loaded first. **MUST** end in `.html` or `.htm`. **MUST NOT** start with `/`. |

### 3.1 Identity semantics

The `id` field identifies the *package and its update lineage* only. Two
bundles with the same `id` are versions of the same package.

- The `id` is a **claim, not proof of authorship**. Publisher identity is
  established through signing (companion `SIGNING` specification), never
  inferred from `id`.
- **Copies are independent.** A copy of a bundle, or another bundle
  reusing its `id`, shares nothing with the original's sign-ins, viewer
  storage or permissions; nor does a file's name or path make two files the
  same.
- The **application digest** — SHA-256 over every non-folder entry outside
  `userdata/` (and outside the signature region, once the companion
  `SIGNING` specification reserves one), names NFC-normalized and sorted
  as UTF-8 bytes, each name and its uncompressed data preceded by a 64-bit
  big-endian length — identifies the application content. It identifies
  content, not its author.
- **Updates.** A newer `version` with the same `id` is an update. It keeps
  the user's document data (`userdata/`, §6); all other viewer storage,
  cookies, caches and credentials of the bundle are cleared, except keys
  **both** versions declare in `storage.retained` (§6). Permissions the new
  version declares that the old one did not are asked for again.

## 4. Recommended and optional fields

Fields marked (R) are recommended; the rest are optional.

| Field | Type | Description |
|---|---|---|
| `description` (R) | string | A short description of the bundle. Max 1000 characters. |
| `author` (R) | object | An object with `name` (required), `email` (optional), and `url` (optional). |
| `created` (R) | string | When **this version** of the bundle was made, as an ISO 8601 date-time (e.g. `"2026-07-24T00:00:00Z"`). The manifest describes one version, so a new `version` **SHOULD** carry a new `created`; it is not the date the bundle was first made. It is shown with the version. |
| `icons` (R) | array | Icon declarations (§5). |
| `permissions` | object | Declared capabilities (§7). If omitted, all permissions default to their specified default values. |
| `storage` | object or string | Storage declaration (§6). If omitted, all state is viewer storage. |
| `rights` | object | Copyright and license information (§8). |
| `viewport` | object | Hints to the viewer for initial window sizing (§9). |
| `content_type` | string | A hint describing the nature of the content. Recommended values: `"game"`, `"presentation"`, `"book"`, `"simulation"`, `"tool"`, `"report"`, `"visualization"`, `"education"`. |
| `short_name` | string | A short form of the title for constrained UI surfaces (Web Application Manifest `short_name` semantics). Max 30 characters. |
| `lang` | string | Primary language of the manifest's human-readable fields, as a BCP 47 language tag. |
| `dir` | string | Base text direction for human-readable manifest fields: `"ltr"`, `"rtl"`, or `"auto"`. |
| `icon` | string | **Deprecated 0.1 form:** path to a single square icon. Still accepted; `icons` takes precedence when both are present. |

### 4.1 Custom fields

Authors and tools **MAY** add their own data to the manifest under a
top-level key that is a reverse-domain name they control (it contains at
least one `.`), for example:

```json
"org.example": { "build": "2026-11-08", "level-pack": "spring" }
```

Field names defined by this specification never contain a `.`, so such
keys cannot collide with future fields. Custom fields are not part of this
specification: they never grant a capability, answer a permission
request, relax the sandbox or make a bundle trusted, since whoever made
the file wrote them. Repackaging tools **MUST** preserve custom fields
(§12). The manifest is readable by anyone holding the file, so custom
fields **MUST NOT** carry secrets.

## 5. The `icons` array

Each element is an object with
[Web Application Manifest](https://www.w3.org/TR/appmanifest/) icon
semantics:

| Field | Type | Description |
|---|---|---|
| `src` | string | Package-relative path to the icon resource. **MUST** resolve within the package boundary. External URLs **MUST NOT** be used and **MUST** be rejected. |
| `sizes` | string | Space-separated dimensions (e.g. `"48x48 96x96"`), or `"any"` for scalable formats. |
| `type` | string | The icon's media type (e.g. `"image/png"`, `"image/svg+xml"`). |
| `purpose` | string | Icon purpose hint (e.g. `"any"`, `"maskable"`, `"monochrome"`). |

SVG icons **MUST NOT** contain script and **MUST NOT** reference external
resources.

## 6. The `storage` object

Bundle content uses standard `localStorage` and IndexedDB; the viewer
supplies the backing implementation. By default all state is **viewer
storage**: kept by the viewer on the device, outside the file,
never written into it. `storage` declares which state is the user's
content (**document data**, saved in `userdata/` and travelling with the
file) and which viewer storage is **retained** (kept when the bundle
is updated). It replaces the 0.1 `permissions.storage` string.

The value is `"none"` or an object:

| Field | Type | Description |
|---|---|---|
| `document` | object | Document data, persisted in the `userdata/` region (`CONTAINER.md` §7). |
| `retained` | object | Viewer storage retained when the bundle is updated (§3.1). |

Each is an object with optional `localStorage` (key patterns: an exact
key, or a prefix with one trailing `*`; `*` elsewhere is literal) and
`indexedDB` (`"database/store"` or `"database/*"`; the database name is
literal) arrays.

```json
"storage": {
  "document":    { "localStorage": ["entry.*"], "indexedDB": ["journal/photos"] },
  "retained": { "localStorage": ["ui.*"] }
}
```

- A bare `"*"` (or an empty database name) **MUST** be ignored and
  **SHOULD** be reported by validators: it would put credentials into the
  file or keep them across updates. Malformed patterns are ignored; a
  malformed `storage` value never stops a bundle opening and counts as no
  declaration.
- **Document data** is read from `userdata/` before content runs and
  persisted back to it. Nothing unlisted is ever written to the file.
- **Retained keys** stay in viewer storage: never written to the file, never
  shared or exported. On update they are kept if both versions declare
  them; all other viewer storage is cleared. A key matching both lists is
  document data. They are for non-sensitive data the user would otherwise
  lose on update: settings, progress, cached public data.
- Credentials, tokens and session state **MUST NOT** be declared as
  document data or as retained, nor data fetched with the user's
  credentials as retained. Caches **SHOULD NOT** be document data.
- `"none"`: no persistent state. No declaration: all state is viewer
  storage and the viewer never writes the file.

**Read-only files:** a bundle whose file can't be written (read-only
media, some share targets) still opens; its document data changes are kept
for the session only.

Unknown members of `storage`, including a `model` member from earlier 0.2
drafts, are ignored. **Compatibility:** the 0.1 form
`permissions.storage` with values `"none"` / `"isolated"` remains
accepted; `"isolated"` equals no declaration. When both forms are
present, the top-level `storage` wins.

## 7. The `permissions` object

Permissions are **declared upfront in the manifest, not requested at
runtime.** Any permission not declared is denied. A declaration is the
bundle's maximum capability request, never an automatic grant: a declared
capability is available only if the user allows it, and the user sees
what a bundle declares.

| Permission | Type | Default | Meaning |
|---|---|---|---|
| `internet` | boolean, string, or object | `false` | Allow network access: any request method, request bodies and WebSockets. In object form, an optional `origins` array limits it to those sites (§7.2). Archival bundles **SHOULD** keep this `false`. |
| `internet.read`, `internet.write`, `network` | — | — | **Deprecated aliases** of `internet` (the 0.2 drafts' split keys and the 0.1 boolean). Still accepted, and merged into one `internet` declaration (§7.2). |
| `camera` | boolean or string | `false` | Allow `getUserMedia` video access. String value is the justification shown to the user. |
| `microphone` | boolean or string | `false` | Allow `getUserMedia` audio access. |
| `geolocation` | boolean or string | `false` | Allow the Geolocation API. |
| `clipboard_read` | boolean, string, or object | `false` | Allow reading the clipboard programmatically (`navigator.clipboard.readText()` / `read()`). Pasting by a user action (keyboard, menu) never requires it. |
| `clipboard_write` | boolean | — | **Accepted, no effect.** Writing text to the clipboard in response to a user activation is available to every bundle, as on the Web; the user is never asked for it. |
| `notifications` | boolean, string, or object | `false` | Allow showing system notifications through the `Notification` API **while the bundle is open**; none appear once it is closed, and each identifies the bundle (its name and icon). |
| `nearby` | boolean, string, or object | `false` | Allow exchanging messages with pwebs on nearby devices (`navigator.portableweb.nearby`) — without the internet. Any pweb naming the same service meets (default: the bundle's own `id`); each side learns the other's declared `id`, `version` and `title` and decides whom to accept. To be defined in a companion specification. |
| `fullscreen` | boolean | `true` | Allow the Fullscreen API. Default-on because of low risk. |
| `peers` | boolean | `false` | Allow inter-bundle communication via local channels. Defined in the companion COMMS specification. |
| `storage` | string | `"isolated"` | **Deprecated 0.1 form** of the storage declaration; see §6. |

Web-platform features that need no declaration (for example the screen
wake lock and speech synthesis) are a matter of the runtime profile, not
the manifest. Speech *recognition* never sends audio to a remote service
outside the bundle's declared `internet` access.

There is deliberately no read-only network permission: any permitted
request — including a safe-method request such as an HTTP GET — can carry
data encoded in its URL. The meaningful limit is **which sites** a bundle
may reach (§7.2), not which methods it may use.

### 7.1 Required and optional declarations

Every declaration is **optional** by default: if the capability is denied
or unimplemented, the bundle still opens and the capability fails with the
standard web-platform denial for that API (`NotAllowedError`, rejected
fetch, etc.) — no novel error types. Authors are expected to handle these
ordinary failure paths.

A bundle **MAY** mark a permission as **required** using object form:

```json
"permissions": {
  "camera": { "required": true, "justification": "Scans QR codes" }
}
```

The object form accepts `required` (boolean, default `false`) and
`justification` (string, shown to the user). A boolean or string
declaration is equivalent to object form with `required: false`.

What follows for the bundle:

- If a **required** capability is unsupported or denied, the user is told
  before the bundle runs without it, or the bundle is not opened.
- An **unknown** permission key in optional form is ignored (the bundle
  opens; the capability is denied). An unknown key marked
  `required: true` is treated as an unsupported required capability.
- A required marking never weakens deny-by-default: it changes what the
  user is told, not what the bundle is granted.

Future versions may define additional permission keys.

### 7.2 The `internet` site list

```json
"internet": {
  "justification": "Loads and saves your issues",
  "origins": ["api.github.com", "https://*.githubusercontent.com", "http://localhost:8080"]
}
```

- Each entry is a host (implying `https://`), `https://host`, `http://host`,
  a leading-wildcard subdomain pattern (`https://*.example.com`, which does
  not match `example.com` itself), and an optional explicit port. Paths,
  queries, credentials, other wildcards and a bare `*` are invalid.
  Invalid entries are ignored; if no valid entry remains, **no** site is
  allowed (fail closed).
- Without `origins`, the permission covers any site.
- With `origins`, the bundle can reach no other host by any means —
  including requests the web engine makes on its own and peer-to-peer
  channels such as WebRTC. The user sees the listed sites, and a changed
  list is asked again.
- Responses from explicitly listed sites may be treated as CORS-allowed
  for that bundle (some services, such as OAuth device-flow endpoints,
  expect native clients and send no CORS headers).
- Merging deprecated aliases: the declaration covers any site if any of
  `internet`, `internet.read`, `internet.write` or `network` is declared
  without a list; otherwise it covers the union of their lists.

### 7.3 Page interface

Beyond standard web APIs, a bundle's pages have `navigator.portableweb`:

- `navigator.portableweb.app` — always present: the bundle's own `id`,
  `version` and `title` from this manifest.
- `navigator.portableweb.viewer` — what this viewer on this device can
  provide (`name`, `version`, `platform`, `formats`, `capabilities`), so a
  bundle can tell "not supported here" from "not allowed". It never says
  what the user allowed.
- `navigator.portableweb.nearby` — present only when `nearby` is declared
  and granted: messages with bundles on nearby devices (host, discover,
  connect, pairing code, remembered pairing). Its interface is described
  in the authoring guide (§10) until a companion specification defines
  it normatively.

## 8. The `rights` object

| Field | Type | Description |
|---|---|---|
| `copyright` | string | Human-readable copyright notice (e.g. `"© 2026 Jane Doe"`). |
| `license` | string | An [SPDX license identifier](https://spdx.org/licenses/) (e.g. `"MIT"`, `"CC-BY-4.0"`, `"CC0-1.0"`, `"proprietary"`). |
| `license_url` | string | URL to the full license text. |
| `contact` | string | Contact for licensing inquiries. |

## 9. The `viewport` object

| Field | Type | Description |
|---|---|---|
| `preferred_width` | integer | Suggested initial window width in CSS pixels. |
| `preferred_height` | integer | Suggested initial window height in CSS pixels. |
| `resizable` | boolean | Whether the window should be resizable. Default: `true`. |
| `min_width` | integer | Minimum window width in CSS pixels. |
| `min_height` | integer | Minimum window height in CSS pixels. |
| `orientation` | string | `"any"` (default), `"portrait"` or `"landscape"`. On devices that show one bundle full screen (phones, tablets), the screen is held in this orientation while the bundle is shown. Ignored on desktop. |

These are hints, not requirements, and may be overridden for the user's
screen. Sizes are integers from 100 to 10000; a
value outside that range, of the wrong type, or an unknown `orientation`
is ignored, never an error.

## 10. Example: minimal valid manifest

```json
{
  "spec_version": "0.2",
  "id": "org.example.minimal",
  "version": "1.0.0",
  "title": "Minimal Example",
  "entry": "index.html"
}
```

## 11. Example: full manifest

```json
{
  "spec_version": "0.2",
  "id": "org.example.field-journal",
  "version": "2.0.0",
  "title": "Field Journal",
  "short_name": "Journal",
  "description": "A personal field journal with photos and notes.",
  "content_type": "tool",
  "lang": "en",
  "dir": "ltr",
  "author": {
    "name": "Jane Doe",
    "email": "jane@example.com",
    "url": "https://janedoe.example.com"
  },
  "created": "2026-07-24T00:00:00Z",
  "icons": [
    { "src": "assets/icon.svg", "sizes": "any", "type": "image/svg+xml" },
    { "src": "assets/icon-192.png", "sizes": "192x192", "type": "image/png" }
  ],
  "entry": "index.html",
  "storage": {
    "document": {
      "localStorage": ["entry.*"],
      "indexedDB": ["journal/photos"]
    },
    "retained": { "localStorage": ["ui.*"] }
  },
  "permissions": {
    "camera": { "required": false, "justification": "Attach photos to entries" },
    "fullscreen": true
  },
  "rights": {
    "copyright": "© 2026 Jane Doe",
    "license": "CC-BY-4.0",
    "license_url": "https://creativecommons.org/licenses/by/4.0/"
  },
  "viewport": {
    "preferred_width": 1280,
    "preferred_height": 800,
    "resizable": true,
    "min_width": 800,
    "min_height": 600
  }
}
```

## 12. Validation

Tools **SHOULD** validate manifests against the schema before a bundle is
shared. A versioned, formal JSON Schema document for this
manifest will be published at
`https://portableweb.org/spec/manifest.schema.json`, alongside reference
bundles, invalid test bundles, and a conformance test suite.

Unknown top-level manifest fields are ignored, and repackaging tools
**SHOULD** preserve fields they do not understand.

## 13. Changelog

- **0.2, unreleased revisions** (2026-12-11, latest) — Public edition
  written from the bundle's side: §3.1, §4.1, §5, §6, §7, §9 and §12 state
  what holds for a bundle instead of viewer procedures (instance keying,
  icon rendering, the degradation rule's export offer, prompts, site-list
  enforcement mechanics). No change to the manifest's form.
- **0.2, unreleased revisions** (2026-12-11, later) — §7.3: the page
  interface `navigator.portableweb` (`app`, `viewer`, `nearby`) is listed. No change
  to the manifest's form.
- **0.2, unreleased revisions** (2026-12-11) — This public edition covers
  the file, the manifest and what authors can rely on; how viewers keep,
  list and update bundles is left to them. §3.1 states what an update
  keeps and clears. The application digest excludes the signature region
  once `SIGNING` reserves one. `nearby` is no longer experimental; its
  interface is described in the authoring guide (§10). No change to the
  manifest's form.
- **0.2, unreleased revisions** (2026-12-03) — Custom fields (§4.1): a
  viewer may act on fields under its own reverse-domain key for its own
  behaviour, never to grant a capability, skip a permission request,
  relax the sandbox or trust the bundle; viewers still ignore every other
  custom key. No change to the manifest's form.
- **0.2, unreleased revisions** (2026-11-28) — `created` is defined as the
  date **this version** was made (a new `version` gets a new `created`),
  not the date the bundle was first made; 0.1 left it open. Viewers may
  order bundles by it. No change to the field's form.
- **0.2, unreleased revisions** (2026-11-21, last) — `nearby`: removed
  the `transport` option on `host()` / `discover()`, `peer.transport`,
  `found.transport` and `conn.transport`; messages are ≤ 60 KB. No
  manifest change.
- **0.2, unreleased revisions** (2026-11-21, later) — `nearby`
  (experimental): remembered pairing — `remember` / `acceptKnown` on
  `host()`, `remember` on `connect()`, `peer.paired` / `conn.paired`,
  `nearby.paired()` / `forget()`; kept by the viewer per copy, never in
  the file. No manifest change.
- **0.2, unreleased revisions** (2026-11-21) — `nearby` (experimental) is
  no longer limited to copies of one bundle: services are named and shared,
  each side sees the other's declared `id`, `version` and `title`. The runtime exposes the bundle's own `id`,
  `version` and `title` (`navigator.portableweb.app`).
- **0.2, unreleased revisions** (2026-11-11) — Permissions: new
  `clipboard_read`; `clipboard_write` accepted with no effect (writing after
  a user activation is available to every bundle); `notifications` takes
  the object form and is limited to while the bundle is open, with the
  bundle identified; `nearby` listed as experimental. Features with no
  permission key belong to the runtime profile; no remote speech
  recognition outside declared network access. New `viewport.orientation`
  (§9) and range rules for size hints. Custom fields under reverse-domain
  keys (§4.1).
- **0.2** (2026-07-24) — Aligned with
  [draft-selvaraj-portableweb-format](https://datatracker.ietf.org/doc/draft-selvaraj-portableweb-format/).
  `spec_version` is now `"0.2"`. `id` redefined as the package identifier
  with explicit identity/copy semantics (§3.1). Singular `icon`
  deprecated in favor of an `icons` array with Web Application Manifest
  semantics (§5). New optional `short_name`, `lang`, `dir`. New top-level
  `storage` object: viewer storage by default, `storage.document`
  allowlist for data saved in the file, `storage.retained` for viewer
  storage kept on update, `"none"`; replaces `permissions.storage`
  (`"isolated"` remains a deprecated alias) with a normative degradation
  rule (§6). Application digest and update semantics (§3.1).
  Permission declarations gain an object form with `required` and
  `justification`; required-vs-optional processing rules added (§7.1).
  Network access is one `internet` permission with an optional `origins`
  site list (§7.2). The 0.1 `network` boolean and the earlier
  `internet.read` / `internet.write` split remain deprecated aliases; a
  read-only tier was dropped because a GET can carry data out as well as a
  POST — the limit that protects users is which sites.
- **0.1** (2026-05-24) — Initial draft. Added `content_type` recommended field
  and `peers` permission; aligned with
  [draft-selvaraj-portableweb-format-01](https://www.ietf.org/archive/id/draft-selvaraj-portableweb-format-01.html).
