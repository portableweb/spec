![The PortableWeb loop: you ask an AI to build interactive web content, it is generated, you pack it as a single .pweb file, and it runs everywhere — phone, Mac, PC, or shared with a friend.](https://portableweb.org/flow.svg)

# Portable Web Content Format (PortableWeb) — Container Specification

**Version:** 0.2 (Draft)  
**Status:** Pre-release. Breaking changes may occur until v1.0.  
**Date:** 2026-12-12  
**Editor:** Omprakash Selvaraj  
**Current version:** <https://portableweb.org/spec/CONTAINER.md> (readable summary: <https://portableweb.org/spec/>)  
**Archived version:** [doi:10.5281/zenodo.25111986](https://doi.org/10.5281/zenodo.25111986) (this version, 0.2 draft, 2026-12-12)

---

## 1. Overview

A **PortableWeb bundle** (`.pweb`) is a single file containing all the HTML, CSS,
JavaScript, and media needed to render an interactive experience, packaged in
a way that can be opened by a PortableWeb viewer on any platform,
entirely offline, without a web server and without requiring a server-hosted
Web origin.

A bundle is a **Portable Web Application Document** — an *application
document* for short: one file that is at once an **application** (it runs)
and a **document** (it is kept, copied, shared and archived like any other
file, and it can hold its user's data). PortableWeb is the file format for
portable web application documents.

PortableWeb treats interactive web content as a **portable, stateful,
user-owned document**: a bundle is opened directly as a file, may carry
its user's data inside the file, keeps other state in the viewer on the
user's device, and has well-defined copy, share, and archival semantics.
How a viewer keeps, lists or updates the bundles a user has opened is up
to the viewer and is not part of this specification.

This document defines the **container format**: how the bytes inside a `.pweb`
file are organized, what files must exist, how a bundle is identified,
and how the archive is validated. The manifest schema and the page
interface are defined in `MANIFEST.md`.

A PortableWeb bundle is content-model agnostic — it may contain a
presentation, game, simulation, educational explainer, personal tool, or any
other interactive content built on web technologies.

## 2. Terminology

The key words **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT**, and **MAY**
in this document are to be interpreted as described in RFC 2119.

- **Portable Web Content Format (PortableWeb)** — the file format defined by this specification. "PortableWeb" is the short form used throughout.
- **Portable Web Application Document (application document)** — a single
  file that is both an application and a document: web content (HTML, CSS,
  JavaScript, media) that a viewer runs, packaged so that it is kept,
  copied, shared and archived like a document, and that may carry its
  user's data inside the file. A PortableWeb bundle is a portable web
  application document. The term was coined by Omprakash Selvaraj
  (2026-11-25); it differs from earlier terms such as *portable web
  publication* (a publication, W3C 2015) and *interactive web document*
  (a composite web resource, 2010) in naming a file that is an application
  and a document at once.
- **Bundle** — a single `.pweb` file conforming to this specification; a
  portable web application document.
- **Viewer** — software that opens a bundle and runs its content in a sandbox.
- **Manifest** — the `manifest.json` file at the root of a bundle archive.
- **Entry file** — the HTML file loaded first, declared in the manifest.
- **Package boundary** — the set of files contained within a bundle. Resources outside this boundary are external resources.
- **Application region** — the immutable portion of a bundle: every entry except those under `userdata/` (§7).
- **User-data region** — the mutable portion of a bundle: entries under the reserved `userdata/` path (§7).

## 3. File extension and media type

- **File extension:** `.pweb`
- **Media type:** `application/vnd.portableweb+zip` ([IANA-registered](https://www.iana.org/assignments/media-types/application/vnd.portableweb+zip), 2026-07-21)
- **Magic bytes:** `50 4B 03 04` (PK\003\004) — the standard ZIP local file header signature.

The file extension, a declared media type, and the ZIP magic bytes are
**candidate-identification hints only** — the ZIP signature is shared by
every ZIP-based format. A candidate file is validated per §4 and §8
before any content from it runs.

## 4. Container format

### 4.1 Outer container

A bundle **MUST** be a valid ZIP archive. The ISO/IEC 21320-1 Document Container
File profile is RECOMMENDED. Specifically:

- The archive **MUST NOT** be encrypted.
- The archive **MUST NOT** be split across multiple files.
- Entries **MUST** use compression method STORED (0) or DEFLATE (8).
- File and directory names inside the archive **MUST** use forward slashes
  (`/`) as path separators, encoded in UTF-8.
- ZIP64 records (APPNOTE 4.3.14–4.3.15 end record and locator, 4.5.3
  extra field) are part of the format. Writers **SHOULD** use them only where a
  value does not fit the classic fields (an entry, offset or directory of
  4 GiB or more, 65,535 entries or more). A classic field **MUST** either
  equal its ZIP64 value or be the value that defers to it (0xFFFF or
  0xFFFFFFFF), so that every reader sees the same archive; the `mimetype`
  entry still has no extra field in its local header (§4.3).
- The archive **MAY** contain bytes that no central-directory record
  refers to (superseded entries, earlier directories — §7.2). Readers
  **MUST** use only the entries listed in the central directory located
  as described in §7.2.

### 4.2 Validation rules

A bundle's archive **MUST** satisfy all of the following; an archive that
does not is invalid and is not opened:

- Entry names **MUST NOT** contain absolute paths (a leading `/`), drive
  letters, or backslash (`\`) path separators.
- Entry names **MUST NOT** contain `.` or `..` path components, in raw or
  percent-encoded form.
- The archive **MUST NOT** contain symbolic links or other entry types
  that resolve outside the package boundary.
- Entry names **MUST** be compared case-sensitively after Unicode
  Normalization Form C (NFC). The archive **MUST NOT** contain duplicate
  entries or entries whose names are equivalent after NFC normalization.

- Entries **MUST NOT** be encrypted (general-purpose flag bits 0 and 6)
  and names **MUST** be valid UTF-8; a name that isn't plain ASCII **MUST**
  have the UTF-8 flag (bit 11) set, so every reader decodes it the same way.
- Each entry's local header **MUST** agree with its central-directory
  record (name, compression method, and — unless a data descriptor is
  used — CRC-32 and sizes); entries **MUST NOT** overlap; and an entry's
  content **MUST** match its declared size and CRC-32 when read.

A bundle **SHOULD** stay within these limits, so it opens everywhere: at
most 20,000 entries; 512 MiB per entry and 2 GiB in total, uncompressed;
1,024 bytes per name, 255 per path segment, 32 segments deep; and no entry
over 1 MiB that expands more than 200 times. Archives far beyond them may
be refused as unsafe.

The application digest and every other comparison of bundles are defined
only for archives that pass these rules: names are hashed after NFC, and
are unique after NFC.

Resource paths are case-sensitive, package-relative paths, and never
resolve outside the package boundary. Bundles **MUST NOT** rely on
platform filesystem behavior (case-insensitive matching, symlink
resolution, separator translation).

### 4.3 The `mimetype` entry

A bundle **MUST** contain a file named `mimetype` at the archive root with:

- **Contents:** the ASCII string `application/vnd.portableweb+zip` with no
  trailing newline or whitespace.
- **Position:** the *first* entry in the ZIP archive.
- **Compression:** STORED (method 0, uncompressed).
- **No extra fields** in the local file header.

This convention (borrowed from EPUB) allows a tool to identify a PortableWeb
bundle by reading the first ~80 bytes of the file, without unpacking the
archive.

### 4.4 The `manifest.json` entry

A bundle **MUST** contain a file named `manifest.json` at the archive root,
encoded as UTF-8 JSON without a byte order mark. The manifest schema is
defined in `MANIFEST.md`. At minimum, the manifest declares:

- The format version the bundle targets.
- The package identifier.
- The bundle version.
- A human-readable title.
- The entry HTML file path.
- Any declared permissions.

Bundle content **SHOULD NOT** read `manifest.json` as a resource; its own
`id`, `version` and `title` are available as `navigator.portableweb.app`
(`MANIFEST.md` §7.3).

### 4.5 The entry file

A bundle **MUST** contain the file referenced by the manifest's `entry`
field. The entry file **MUST** have a `.html` or `.htm` extension and **MUST**
be valid HTML5.

The entry file is loaded first, in a sandbox. All other files in the
bundle are addressable from it using relative paths.

## 5. Recommended file layout

The following layout is **RECOMMENDED** but not required. Bundles MAY use
any layout consistent with §4.

```
example.pweb (zip)
├── mimetype                  (required, first, uncompressed)
├── manifest.json             (required, at root)
├── index.html                (required, entry file)
├── assets/                   (recommended: images, fonts, icons)
├── scripts/                  (recommended: JavaScript files)
├── styles/                   (recommended: CSS files)
├── media/                    (recommended: audio and video)
├── data/                     (recommended: JSON and static data)
└── userdata/                 (reserved: embedded user data, §7)
```

## 6. Reserved paths

The following paths at the archive root are reserved by this specification.
Bundles **MUST NOT** create files at these paths except as specified by
this document or an explicit PortableWeb sub-specification:

- `mimetype`
- `manifest.json`
- `META-INF/` (reserved for signature manifests and integrity data)
- `userdata/` (reserved for the mutable user-data region, §7)
- `.well-known/` (reserved for future use)

## 7. Package regions

A bundle is divided into two regions:

**The application region** is every entry except those under `userdata/`.
It contains the author-supplied application: the mimetype, manifest, entry
file, and all packaged resources. It never changes while the bundle runs.

**The user-data region** is the set of entries under the reserved
`userdata/` path. It holds the document data of bundles that declare it
(`storage.document`, `MANIFEST.md` §6). Bundle content reaches it only
through `localStorage` and IndexedDB; it never writes to the archive
directly and is never served the region's entries as resources.

Rules:

- A bundle that declares no document data has no `userdata/` region.
- Publisher signatures (companion `SIGNING` specification) **MUST** cover
  the application region — including the manifest and its storage
  declaration — and **MUST NOT** cover the user-data region, so ordinary
  use does not invalidate the publisher's signature.
- Changes to the user-data region are saved into the file in one of the
  two forms of §7.2.

### 7.1 Layout of the user-data region

| Entry | Content |
|---|---|
| `userdata/store.json` | The **store document**, UTF-8 JSON: `format_version` (the store document's own version, currently `"0.1"`; independent of the manifest's `spec_version`), `bundle_id` (the manifest `id`), `updated` (ISO 8601), `local_storage` (object of the declared `localStorage` keys and their string values) and, when the bundle declares IndexedDB stores, `indexeddb` (database schemas and records of the declared stores). The same document is the `.pwebdata` export format. |
| `userdata/blobs/<sha256>` | One entry per binary value of an IndexedDB record (Blob, File, ArrayBuffer, typed array), named by the lowercase hex SHA-256 of its bytes and referenced from `store.json` by that hash. Content-addressed: identical values are stored once. Written STORED (photos and audio are already compressed). |

No other entry under `userdata/` is defined by this version. Readers
ignore entries they do not understand, and they may be dropped when the
region is rewritten. The detailed schema of the
store document is defined in the companion `STORAGE` specification.

### 7.2 Saved changes in the file

Saved changes take one of two forms:

1. **Full rewrite.** The archive is rebuilt with the application region
   copied unchanged (same entries, order, compressed bytes and CRCs) and a
   new user-data region.
2. **Append commit.** Only the changed user-data entries, followed by a
   new central directory and end-of-central-directory (EOCD) record, are
   added at the end of the file:

   ```
   [mimetype][manifest][app…][userdata…][CD₁][EOCD₁]
   [changed userdata…][CD₂][EOCD₂ + commit record]
   ```

   The new central directory lists every live entry: the application
   region at its original offsets, unchanged user-data entries where they
   already are, and the new ones. The application region is never moved
   or modified. The EOCD's ZIP comment carries a **commit record**:

   ```
   pweb-commit:1 seq=<n> cd-crc32=<8 lowercase hex digits>
   ```

   where `seq` increases by one per commit and `cd-crc32` is the CRC-32 of
   the bytes of the central directory that EOCD points to.

**Reading.** A reader takes the last EOCD in the file. Ordinary ZIP tools
see only that directory, so an append-committed bundle remains a valid
ZIP archive. If its commit record does not match its directory, the file
ends in an incomplete commit (an interrupted save): such a file, or one
with bytes after its last EOCD, is **not valid for sharing**, because
different readers could read it as different bundles.

**Shared files.** Superseded entries and earlier directories remain as
unreferenced bytes until the next full rewrite. A file that is shared or
exported **MUST** be a full rewrite, so it carries no earlier versions or
deleted user data.

## 8. Bundle identification and processing

A file is a *candidate* PortableWeb bundle if any
of the following are true:

1. The file extension is `.pweb`.
2. The file's declared media type is `application/vnd.portableweb+zip`.
3. The first ZIP entry is a STORED file named `mimetype` containing exactly
   `application/vnd.portableweb+zip`.

Candidate identification is a hint only. A candidate is opened only after
its ZIP structure and limits (§4.1–§4.2), its `mimetype` entry (§4.3) and
its manifest (`MANIFEST.md`) validate; its declared capabilities and
storage are then applied and its entry file runs in a sandbox. A validator
checks the first three without executing content.

## 9. Versioning

The container format and manifest schema share a single format version.
This document describes format version **0.2**.

**Before v1.0**, the format is a draft: revisions **MAY** make breaking
corrections, and every breaking change **MUST** be listed in the
changelog. Bundles declaring 0.1 remain valid.

**From v1.0 onward**, the format is append-only: new features are added in
new format versions, existing features are never removed, and a bundle
declaring `spec_version: "1.0"` remains valid in every later version.
This guarantee is the foundation of the PortableWeb archival promise.

## 10. Interoperability Considerations

PortableWeb bundles are ZIP-based containers with a manifest that identifies
the package structure, entry resource, declared capabilities, and packaged
resources.

Bundles **MUST** use UTF-8 for manifest data and resource identifiers, and
resource paths are case-sensitive, package-relative paths (§4.2).

Bundles may contain common web resource formats including HTML, CSS,
JavaScript, JSON, images, fonts, audio, and video. Rendering of optional
web platform features, media codecs and device APIs varies between web
engines. Bundle authors **SHOULD** use widely supported web standards and
**SHOULD** declare requested capabilities in the manifest. Unknown
manifest fields are ignored, and repackaging tools **SHOULD** preserve
them.

A bundle **SHOULD** work from the resources it contains alone, unless its
manifest declares network access and the user allows it.

## 11. Security Considerations

PortableWeb files may contain active web content including HTML, CSS,
JavaScript, WebAssembly, and other resources, and are treated as untrusted
content.

### Sandboxed execution

A bundle runs in a sandbox: it has no access to the host, local files,
device APIs, credentials, cookies, other bundles or the network except
what its manifest declares and the user allows. It cannot register Service
Workers or run after it is closed.

### Permission model

A manifest's declared capabilities are a request, not a grant: anything
undeclared is denied, and a declared capability is available only if the
user allows it. A `required` marking (`MANIFEST.md` §7) changes what the
user is told, never what the bundle is granted.

### Identity and copy semantics

Bundles are freely copyable files. The manifest `id` is a claim, not proof
of authorship: a copy, or another bundle reusing an `id`, shares nothing
with the original's sign-ins, storage or permissions.

### Credentials and tokens

Credentials, OAuth tokens, API keys, and similar secrets **MUST NOT** be
embedded in a portable `.pweb` file, including its user-data region —
copying or sharing the file would ship the secrets with it. Keep them in
viewer storage (keys not listed in `storage.document`).

### Confidentiality and integrity

The container format itself provides no confidentiality, integrity, or
authentication. Where these properties are required, they **SHOULD** be
provided externally (e.g., HTTPS during transport, OS file protections, or
cryptographic signing). Cryptographic signing of bundles is defined in the
companion `SIGNING` specification; signature scope follows §7.

### ZIP container security

The validation rules of §4.2 protect against decompression bombs and
excessive resource use; duplicate, ambiguous or normalization-equivalent
names; absolute paths and path traversal (`../`); symbolic links and
platform-specific path handling; and mismatches between ZIP metadata and
content. Archives that break them are not opened.

### User data in shared files

A bundle with document data carries its user's data inside the file, so
sharing the file shares that data; a copy without the user-data region is
the application alone. A shared file carries no superseded or deleted user
data (§7.2).

## 12. Out of scope (for v0.2)

The following are intentionally not specified in this document and will be
addressed in companion specifications:

- The manifest schema in full detail → `MANIFEST.md`
- The runtime sandbox, security model, and origin algorithm → `SANDBOX.md`
- Storage algorithms beyond the layout and commit rules of §7 (store
  document schema, restore and sync, locking, quotas, autosave) →
  `STORAGE.md`
- The frozen subset of web platform features per spec version → `RUNTIME-PROFILE.md`
- Cryptographic signing of bundles → `SIGNING.md`
- Communication between bundles on nearby devices (the `nearby`
  interface and protocol) → `COMMS.md`

## 13. License

This specification is licensed under
[Creative Commons Attribution 4.0 International (CC-BY-4.0)](https://creativecommons.org/licenses/by/4.0/).

The specification tools and example bundles in the spec repository are
licensed under the MIT License. Viewer applications are licensed by their
authors; the PortableWeb viewer apps are proprietary.

PortableWeb™ and the PortableWeb icon are trademarks of Omprakash Selvaraj.
Patent applications are pending (U.S. Application No. 64/217,371); this
licence covers the text of the specification, not patents. Copyright,
licences, trademarks and patents: <https://portableweb.org/legal/>.

## 14. Changelog

- **0.2, unreleased revisions** (2026-12-11, latest) — Public edition
  written from the bundle's side: requirements are stated for files,
  writers and readers of the format; viewer procedures (when and how to
  save, recovery, compaction thresholds, version-mismatch handling,
  privileged manifest handling, sandbox implementation) are left to
  viewers. Validation (§4.2), the append-commit form (§7.2) and the
  archival promise (§9) are unchanged in substance. The reference viewer's
  limits become the limits bundles should stay within.
- **0.2, unreleased revisions** (2026-12-11, later) — §13: the MIT licence
  covers the spec repository's tools and examples; viewer applications are
  licensed by their authors. No change to conformance.
- **0.2, unreleased revisions** (2026-12-11) — This public edition covers
  the file and what authors can rely on: §1 leaves how viewers keep and
  update bundles to them, §8 shortens the processing order, §11 drops
  sharing-flow advice; the overview's "within or alongside the file" is
  reworded (user data in the file, other state in the viewer). No change
  to the file format.
- **0.2, unreleased revisions** (2026-11-25) — §1, §2: the term
  **Portable Web Application Document** (*application document*) for what a
  bundle is — an application and a document in one file. Terminology only;
  no change to conformance.
- **0.2, unreleased revisions** (2026-11-18, later) — §4.1: viewers MUST
  read ZIP64 (was MAY reject); writers use it only where needed; classic
  fields must agree with the ZIP64 ones.
- **0.2, unreleased revisions** (2026-11-18) — §4.2 spelled out what
  "valid ZIP" and "no mismatch between metadata and content" mean at open:
  no encrypted entries, UTF-8 names flagged as UTF-8, local headers that
  agree with the directory, no overlapping entries, content that matches
  its size and CRC-32; the reference viewer's limits; the application
  digest is defined only for archives that pass §4.2. §7.2: the
  earlier-commit fallback is for the viewer's own copy; files from
  elsewhere that need it SHOULD be refused.
- **0.2, unreleased revisions** (2026-11-11) — Layout of the user-data
  region (`userdata/store.json`, content-addressed `userdata/blobs/`,
  §7.1). Append commits with a commit record in the EOCD comment, torn-commit
  recovery and mandatory compaction, alongside full rewrites (§7.2).
  Unreferenced bytes allowed; ZIP64 not required (§4.1). User-data entries
  are never served to content; files are compacted before they leave the
  viewer.
- **0.2** (2026-07-24) — Substantial architectural revision. Container validation raised to
  MUST-level (path prohibitions, NFC-normalized duplicate rejection,
  STORED/DEFLATE only, mandatory limits) — *breaking correction*.
  Reserved `userdata/` root path; defined immutable application region
  and mutable user-data region with signature scope. Extension, media
  type, and magic bytes downgraded to candidate-identification hints;
  added the ten-step normative processing model and conformance classes.
  Versioning rewritten: pre-1.0 breaking corrections permitted, archival
  promise applies from v1.0 — *breaking correction*. New security
  subsections: identity/copy semantics, credentials and tokens, user data
  in shared files.
- **0.1** (2026-05-24) — Initial draft. Defines container format, mimetype
  convention, manifest requirement, entry file requirement, and reserved paths.
