---
title: "Portable Web Content Format (PortableWeb): Container and Manifest for Portable Web Application Documents"
abbrev: "portableweb-format"
docname: draft-selvaraj-portableweb-format-03
category: info
submissiontype: IETF
ipr: trust200902
area: Applications and Real-Time
keyword:
  - portable web content format
  - portableweb
  - pweb
  - portable
  - web content
  - offline
  - bundle
  - interactive
  - user-owned
  - stateful document

stand_alone: yes
smart_quotes: no
pi:
  toc: yes
  sortrefs: yes
  symrefs: yes

author:
  - name: Omprakash Selvaraj
    email: maintainer@portableweb.org
    uri: https://portableweb.org

normative:
  RFC2119:
  RFC3629:
  RFC6234:
  RFC8174:
  RFC1951:
    title: DEFLATE Compressed Data Format Specification version 1.3
    author:
      - ins: P. Deutsch
    date: 1996-05
  RFC8259:
    title: The JavaScript Object Notation (JSON) Data Interchange Format
    author:
      - ins: T. Bray
    date: 2017-12
  ISO21320:
    title: "ISO/IEC 21320-1: Document Container File — Part 1: Core"
    target: https://www.iso.org/standard/60101.html
    date: 2015
  UAX15:
    title: "Unicode Standard Annex #15: Unicode Normalization Forms"
    target: https://www.unicode.org/reports/tr15/
  BCP47:
    title: Tags for Identifying Languages
    target: https://www.rfc-editor.org/info/bcp47

informative:
  RFC6838:
    title: Media Type Specifications and Registration Procedures
    author:
      - ins: N. Freed
      - ins: J. Klensin
      - ins: T. Hansen
    date: 2013-01
  EPUB3:
    title: EPUB 3.3
    target: https://www.w3.org/TR/epub-33/
    date: 2023
  MINIAPP:
    title: MiniApp Packaging
    target: https://www.w3.org/TR/miniapp-packaging/
    date: 2023
  SEMVER:
    title: Semantic Versioning 2.0.0
    target: https://semver.org/
    date: 2013
  SPDX:
    title: SPDX License List
    target: https://spdx.org/licenses/
  ZIP:
    title: APPNOTE.TXT — .ZIP File Format Specification
    target: https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT
  WASM:
    title: WebAssembly Core Specification
    target: https://www.w3.org/TR/wasm-core-2/
    date: 2022
  WAM:
    title: Web Application Manifest
    target: https://www.w3.org/TR/appmanifest/
    date: 2023
  WEBBUNDLES:
    title: Web Bundles
    target: https://wpack-wg.github.io/bundled-responses/draft-ietf-wpack-bundled-responses.html
  AUTHORING:
    title: "Authoring PortableWeb bundles: a guide for AI tools and developers"
    target: https://portableweb.org/authoring.md
  IWA:
    title: Isolated Web Apps Explainer
    target: https://github.com/WICG/isolated-web-apps/blob/main/README.md

--- abstract

This document defines the Portable Web Content Format (PortableWeb),
a file format for packaging interactive web content, including HTML,
CSS, JavaScript, and associated media, into a single self-contained,
portable file. A PortableWeb bundle (`.pweb` file) can be saved, copied,
shared, and opened on any platform, entirely offline, without a web
server and without requiring a server-hosted Web origin.

A bundle is a portable web application document: one file that is both
an application and a document, which a user keeps, copies, and shares and
which may carry the data its user created. Its user's data is saved
inside the file; other state stays on the user's device.

This document defines the container format, the manifest schema, the
storage of user data within a bundle, and the declaration of permissions,
at format version 0.2.

--- middle

# Introduction

AI-assisted tools have changed who creates interactive web content.
Applications — presentations, educational simulations, small games, data
visualizations, personal tools, and scientific models — that previously
required professional software development are now routinely created by
people who are not developers, by describing the desired application in
natural language. Interactive applications have thereby become a category
of user-created document, comparable to word-processing documents,
spreadsheets, and slide decks. Unlike those categories, however,
interactive web applications have no native file format: no
platform-independent, self-contained, immediately runnable unit that can
be saved, shared, and kept — together with its user's data — independent
of hosting infrastructure, accounts, and toolchains.

Several existing technologies package or describe web content (see
Section 3), and some — notably EPUB {{EPUB3}} and W3C MiniApp Packaging
{{MINIAPP}} — already define ZIP-based containers with manifests. What no
existing technology standardizes is the treatment of an interactive web
artifact as a **portable, stateful, user-owned document**:

- Opening an interactive web artifact directly as a file, the way a PDF
  or word-processing document is opened, without installation and without
  a hosting platform.

- Saving the user's data back into that file, so that the document and
  its data travel together, while other state stays in the viewer on the
  user's device.

- Well-defined copy, rename, move, save-as, export, and archival
  semantics for both the content and its state.

- Updates that replace the application while keeping the user's data,
  with no installation into a host platform required.

- Content built on standard HTML, CSS, and JavaScript, which anyone can
  create, by hand or with an AI tool.

The Portable Web Content Format (PortableWeb) addresses this gap.
A `.pweb` bundle is a single file
that contains all the HTML, CSS, JavaScript, and media required to render an
interactive experience. It can be opened by a PortableWeb viewer
on any platform — desktop, mobile, or otherwise — entirely offline, without
deployment infrastructure, without requiring a server-hosted Web origin, and
without being confined to a web browser. The content inside is built
entirely on standard web technologies, keeping the format firmly within the
web platform ecosystem.

The format is content-model agnostic. A PortableWeb bundle may contain a
book, a game, an interactive presentation, an educational simulation, a 3D
experience, a scientific model, a personal tool, or any other interactive
content built on web technologies. The format imposes no constraints on the
content model.

## Design Goals

The PortableWeb format is designed to:

- Run on any platform, entirely offline, from one file.
- Behave like a document: saveable, copyable, shareable, and archivable.
- Carry the user's own data inside the file, while secrets and caches
  stay on the device.
- Let a newer version replace the application without losing the user's
  data.
- Declare capabilities and permissions upfront in a structured manifest;
  everything undeclared is denied.
- Be built with standard HTML, CSS, and JavaScript, so that anyone can
  make a bundle, by hand or with an AI tool.
- Provide a stable, versioned format with a long-term archival guarantee
  from version 1.0 onward.
- Be identifiable without unpacking (via magic bytes and a mimetype
  entry).

## Scope of This Document

This document defines:

1. Copies, identity, and updates (Section 4).
2. The container format: how a `.pweb` file is structured as a ZIP
   archive and validated, including the user-data region (Section 5).
3. The manifest schema, including the storage declaration, permissions,
   and the page interface (Section 6).
4. Security considerations (Section 9).
5. IANA considerations for the `application/vnd.portableweb+zip` media
   type (Section 10).

The following are out of scope for this document and may be addressed in
companion specifications:

- The frozen subset of web platform features per format version
  (`RUNTIME-PROFILE`).
- Cryptographic signing of bundles (`SIGNING`).
- A normative definition of the page interface for communication between
  bundles on nearby devices (`nearby`), described informatively in the
  PortableWeb authoring guide {{AUTHORING}}.

# Terminology

The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT",
"SHOULD", "SHOULD NOT", "RECOMMENDED", "NOT RECOMMENDED", "MAY", and
"OPTIONAL" in this document are to be interpreted as described in
BCP 14 {{RFC2119}} {{RFC8174}} when, and only when, they appear in all
capitals, as shown here.

The following terms are used throughout this document:

**Portable Web Content Format (PortableWeb):**
: The file format defined by this specification for packaging
  interactive web
  content into a single self-contained, portable bundle. "PortableWeb" is
  used as the short form throughout this document.

**Bundle:**
: A single `.pweb` file conforming to this specification.

**Portable Web Application Document (application document):**
: What a bundle is: a single transferable file that is both an
  application, whose web resources a viewer executes, and a document,
  which is kept, copied, shared and archived as a file and may carry the
  data its user created inside it.

**Viewer:**
: Software that opens a bundle and runs its content in a sandbox.

**Manifest:**
: The `manifest.json` file at the root of a bundle archive.

**Entry file:**
: The HTML file loaded first, declared in the manifest.

**Package boundary:**
: The set of files contained within a bundle. Resources outside this
  boundary are external resources.

**Application region:**
: The immutable portion of a bundle: every entry except those under the
  reserved `userdata/` path (Section 5.9).

**User-data region:**
: The mutable portion of a bundle: entries under the reserved `userdata/`
  path, holding the bundle's document data (Sections 5.9 and 6.6).

**Application digest:**
: A SHA-256 digest over the application region, computed as defined in
  Section 4.2. Equal digests mean the same application content.

**Document data:**
: State the manifest declares to be the user's content; it is persisted in
  the user-data region and travels with the file (Section 6.6).

**Viewer storage:**
: State kept on the user's device outside the bundle file: everything a
  bundle stores that is not document data (Section 6.6).

**Retained storage:**
: Viewer-storage keys a manifest declares non-sensitive and worth
  keeping, such as settings, progress, or rebuildable cached data, which is
  kept when the bundle is updated (Sections 4.2 and 6.6).

**Package identifier:**
: The manifest `id` field, identifying the application or content package
  and its update lineage (Section 4.2).

# Relationship to Existing Technologies

PortableWeb overlaps in mechanism with several existing technologies while
differing in purpose. This section positions the format relative to each;
none of the following statements are normative.

**EPUB** {{EPUB3}}:
: A ZIP-based packaged document format for reflowable publications.
  PortableWeb borrows EPUB's `mimetype` first-entry identification
  convention. EPUB's content model is a book — its scripting support is an
  enhancement to a reading experience, not a general-purpose runtime, and
  it defines no capability or permission model for interactive content.

**W3C MiniApp Packaging** {{MINIAPP}}:
: Defines a ZIP package, manifest, offline launch, and signature scheme
  for "mini apps" hosted inside super-app platforms. MiniApps are an
  application-distribution mechanism for a platform ecosystem: content is
  installed into and managed by a host platform, uses platform-specific
  (non-standard-web) component and API models, and has no concept of the
  package as a user-owned document carrying its own mutable state.
  PortableWeb differs on each of these points: standard HTML/CSS/JS
  content, direct file open with no platform registration, and
  document-style state and copy semantics.

**Web Application Manifest** {{WAM}}:
: Describes how an already-deployed, server-hosted web application
  presents itself when installed on a device. It is a descriptor for an
  origin-hosted experience, not a packaging format. PortableWeb reuses
  Web Application Manifest field semantics where practical (Section 6)
  rather than inventing incompatible metadata.

**Web Bundles** {{WEBBUNDLES}}:
: A network-transport packaging of HTTP exchanges. Designed as a
  transport optimization; never achieved broad implementation as a
  document format, and defines no manifest, permission, storage, or
  lifecycle model.

**Isolated Web Apps / Signed Web Bundles** {{IWA}}:
: A Chromium-led proposal that packages a web application in a signed Web
  Bundle and installs it with a stronger-than-web security posture. IWAs
  are applications — installation-first, update-managed, signed by
  publisher identity — not documents; there is no direct-open file
  lifecycle and no embedded user state.

**Hosted Progressive Web Apps:**
: Server-hosted applications with offline caching. The application lives
  at an origin and disappears when the origin does; there is no file the
  user owns.

**Native application packages** (APK, MSIX, dmg, etc.):
: Platform-specific application distribution with full OS integration and
  correspondingly heavyweight trust, signing, and store requirements.
  Not portable across platforms, and not documents.

**WebAssembly** {{WASM}}:
: A runtime technology, not a distribution format. WebAssembly modules
  may be used as resources within a PortableWeb bundle — alongside HTML,
  CSS, and JavaScript — where high-performance code execution is needed.
  WebAssembly defines no packaging structure, manifest, viewer model, or
  permission system; the relationship is complementary.

In summary: existing formats either package **applications for a platform**
(MiniApp, IWA, native packages), package **static or book-like documents**
(PDF, EPUB), or describe **server-hosted experiences** (Web Application
Manifest, PWAs, Web Bundles). PortableWeb packages **interactive web
content as a portable, stateful, user-owned document**, without
installing anything into a host platform.

# Copies, Identity, and Updates

## Copies

A bundle is opened directly as a file; nothing has to be installed into
the host platform or obtained from a store first. Copying the file gives
an independent, fully usable copy, carrying its own copy of the user's
data. Sign-ins, settings, and caches (viewer storage) stay on the device:
never in the file, never in a copy. A bundle runs while it is open: it has
no background execution, no execution at system startup, no push
delivery, and no Service Workers. How a viewer keeps, lists, or updates
the bundles a user has opened is up to the viewer and is not part of this
specification.

## Identity and Updates

The `id` field identifies the *package and its update lineage* only. Two
bundles with the same `id` are versions of the same package.

- The `id` is a **claim, not proof of authorship**. Publisher identity is
  established through signing (companion `SIGNING` specification), never
  inferred from `id`.
- **Copies are independent.** A copy of a bundle, or another bundle
  reusing its `id`, shares nothing with the original's sign-ins, viewer
  storage or permissions; nor does a file's name or path make two files the
  same.
- The **application digest** — SHA-256 {{RFC6234}} over every non-folder entry outside
  `userdata/` (and outside the signature region, once the companion
  `SIGNING` specification reserves one), names NFC-normalized and sorted
  as UTF-8 bytes, each name and its uncompressed data preceded by a 64-bit
  big-endian length — identifies the application content. It identifies
  content, not its author.
- **Updates.** A newer `version` with the same `id` is an update. It keeps
  the user's document data (`userdata/`, Section 6.6); all other viewer storage,
  cookies, caches and credentials of the bundle are cleared, except keys
  **both** versions declare in `storage.retained` (Section 6.6). Permissions the new
  version declares that the old one did not are asked for again.

# Container Format

## File Extension and Media Type

- **File extension:** `.pweb`
- **Media type:** `application/vnd.portableweb+zip` ([IANA-registered](https://www.iana.org/assignments/media-types/application/vnd.portableweb+zip), 2026-07-21)
- **Magic bytes:** `50 4B 03 04` (PK\003\004) — the standard ZIP local file header signature.

The file extension, a declared media type, and the ZIP magic bytes are
**candidate-identification hints only** — the ZIP signature is shared by
every ZIP-based format. A candidate file is validated per Section 5.2 and Section 5.10
before any content from it runs.

## Outer Container

A bundle MUST be a valid ZIP archive {{ZIP}}. The ISO/IEC 21320-1 {{ISO21320}} Document Container
File profile is RECOMMENDED. Specifically:

- The archive MUST NOT be encrypted.
- The archive MUST NOT be split across multiple files.
- Entries MUST use compression method STORED (0) or DEFLATE (8) {{RFC1951}}.
- File and directory names inside the archive MUST use forward slashes
  (`/`) as path separators, encoded in UTF-8 {{RFC3629}}.
- ZIP64 records (APPNOTE 4.3.14–4.3.15 end record and locator, 4.5.3
  extra field) are part of the format. Writers SHOULD use them only where a
  value does not fit the classic fields (an entry, offset or directory of
  4 GiB or more, 65,535 entries or more). A classic field MUST either
  equal its ZIP64 value or be the value that defers to it (0xFFFF or
  0xFFFFFFFF), so that every reader sees the same archive; the `mimetype`
  entry still has no extra field in its local header (Section 5.4).
- The archive MAY contain bytes that no central-directory record
  refers to (superseded entries, earlier directories — Section 5.9.2). Readers
  MUST use only the entries listed in the central directory located
  as described in Section 5.9.2.

## Container Validation Rules

A bundle's archive MUST satisfy all of the following; an archive that
does not is invalid and is not opened:

- Entry names MUST NOT contain absolute paths (a leading `/`), drive
  letters, or backslash (`\`) path separators.
- Entry names MUST NOT contain `.` or `..` path components, in raw or
  percent-encoded form.
- The archive MUST NOT contain symbolic links or other entry types
  that resolve outside the package boundary.
- Entry names MUST be compared case-sensitively after Unicode
  Normalization Form C (NFC) {{UAX15}}. The archive MUST NOT contain duplicate
  entries or entries whose names are equivalent after NFC normalization.

- Entries MUST NOT be encrypted (general-purpose flag bits 0 and 6)
  and names MUST be valid UTF-8; a name that isn't plain ASCII MUST
  have the UTF-8 flag (bit 11) set, so every reader decodes it the same way.
- Each entry's local header MUST agree with its central-directory
  record (name, compression method, and — unless a data descriptor is
  used — CRC-32 and sizes); entries MUST NOT overlap; and an entry's
  content MUST match its declared size and CRC-32 when read.

A bundle SHOULD stay within these limits, so it opens everywhere: at
most 20,000 entries; 512 MiB per entry and 2 GiB in total, uncompressed;
1,024 bytes per name, 255 per path segment, 32 segments deep; and no entry
over 1 MiB that expands more than 200 times. Archives far beyond them may
be refused as unsafe.

The application digest and every other comparison of bundles are defined
only for archives that pass these rules: names are hashed after NFC, and
are unique after NFC.

Resource paths are case-sensitive, package-relative paths, and never
resolve outside the package boundary. Bundles MUST NOT rely on
platform filesystem behavior (case-insensitive matching, symlink
resolution, separator translation).

## The `mimetype` Entry

A bundle MUST contain a file named `mimetype` at the archive root with:

- **Contents:** the ASCII string `application/vnd.portableweb+zip` with no
  trailing newline or whitespace.
- **Position:** the *first* entry in the ZIP archive.
- **Compression:** STORED (method 0, uncompressed).
- **No extra fields** in the local file header.

This convention (borrowed from EPUB) allows a tool to identify a PortableWeb
bundle by reading the first ~80 bytes of the file, without unpacking the
archive.

## The `manifest.json` Entry

A bundle MUST contain a file named `manifest.json` at the archive root,
encoded as UTF-8 JSON without a byte order mark. The manifest schema is
defined in Section 6. At minimum, the manifest declares:

- The format version the bundle targets.
- The package identifier.
- The bundle version.
- A human-readable title.
- The entry HTML file path.
- Any declared permissions.

Bundle content SHOULD NOT read `manifest.json` as a resource; its own
`id`, `version` and `title` are available as `navigator.portableweb.app`
(Section 6.7.3).

## The Entry File

A bundle MUST contain the file referenced by the manifest's `entry`
field. The entry file MUST have a `.html` or `.htm` extension and MUST
be valid HTML5.

The entry file is loaded first, in a sandbox. All other files in the
bundle are addressable from it using relative paths.

## Recommended File Layout

The following layout is RECOMMENDED but not required. Bundles MAY use
any layout consistent with Section 5.2.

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
└── userdata/                 (reserved: user data, Section 5.9)
```

## Reserved Paths

The following paths at the archive root are reserved by this specification.
Bundles MUST NOT create files at these paths except as specified by
this document or an explicit PortableWeb sub-specification:

- `mimetype`
- `manifest.json`
- `META-INF/` (reserved for signature manifests and integrity data)
- `userdata/` (reserved for the mutable user-data region, Section 5.9)
- `.well-known/` (reserved for future use)

## Package Regions

A bundle is divided into two regions:

**The application region** is every entry except those under `userdata/`.
It contains the author-supplied application: the mimetype, manifest, entry
file, and all packaged resources. It never changes while the bundle runs.

**The user-data region** is the set of entries under the reserved
`userdata/` path. It holds the document data of bundles that declare it
(`storage.document`, Section 6.6). Bundle content reaches it only
through `localStorage` and IndexedDB; it never writes to the archive
directly and is never served the region's entries as resources.

Rules:

- A bundle that declares no document data has no `userdata/` region.
- Publisher signatures (companion `SIGNING` specification) MUST cover
  the application region — including the manifest and its storage
  declaration — and MUST NOT cover the user-data region, so ordinary
  use does not invalidate the publisher's signature.
- Changes to the user-data region are saved into the file in one of the
  two forms of Section 5.9.2.

### Layout of the User-Data Region

| Entry | Content |
|---|---|
| `userdata/store.json` | The **store document**, UTF-8 JSON: `format_version` (the store document's own version, currently `"0.1"`; independent of the manifest's `spec_version`), `bundle_id` (the manifest `id`), `updated` (ISO 8601), `local_storage` (object of the declared `localStorage` keys and their string values) and, when the bundle declares IndexedDB stores, `indexeddb` (database schemas and records of the declared stores). The same document is the `.pwebdata` export format. |
| `userdata/blobs/<sha256>` | One entry per binary value of an IndexedDB record (Blob, File, ArrayBuffer, typed array), named by the lowercase hex SHA-256 of its bytes and referenced from `store.json` by that hash. Content-addressed: identical values are stored once. Written STORED (photos and audio are already compressed). |

No other entry under `userdata/` is defined by this version. Readers
ignore entries they do not understand, and they may be dropped when the
region is rewritten. The detailed schema of the
store document is defined in the companion `STORAGE` specification.

### Saved Changes in the File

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
exported MUST be a full rewrite, so it carries no earlier versions or
deleted user data.

## Bundle Identification and Processing

A file is a *candidate* PortableWeb bundle if any
of the following are true:

1. The file extension is `.pweb`.
2. The file's declared media type is `application/vnd.portableweb+zip`.
3. The first ZIP entry is a STORED file named `mimetype` containing exactly
   `application/vnd.portableweb+zip`.

Candidate identification is a hint only. A candidate is opened only after
its ZIP structure and limits (Sections 5.2 to 5.3), its `mimetype` entry (Section 5.4) and
its manifest (Section 6) validate; its declared capabilities and
storage are then applied and its entry file runs in a sandbox. A validator
checks the first three without executing content.

## Versioning and Compatibility

The container format and manifest schema share a single format version.
This document describes format version **0.2**.

**Before v1.0**, the format is a draft: revisions MAY make breaking
corrections, and every breaking change MUST be listed in the
changelog. Bundles declaring 0.1 remain valid.

**From v1.0 onward**, the format is append-only: new features are added in
new format versions, existing features are never removed, and a bundle
declaring `spec_version: "1.0"` remains valid in every later version.
This guarantee is the foundation of the PortableWeb archival promise.

# Manifest Schema

## Overview

Every PortableWeb bundle contains a `manifest.json` file at its archive root.
The manifest is the bundle's metadata: it identifies the package, declares
its entry point, declares its storage model and requested capabilities, and
carries rights and authorship information.

Where a manifest field has an equivalent in the
Web Application Manifest {{WAM}}, this
specification reuses the established semantics rather than inventing
incompatible ones. The manifest declares the bundle's *maximum capability
request*; a declaration is a request, never a grant (Section 6.7).

This section defines the manifest schema for format version 0.2.

## Format

The manifest MUST be a valid JSON {{RFC8259}} document encoded as UTF-8 without a
byte order mark. The top-level value MUST be an object.

## Required Fields

| Field | Type | Description |
|---|---|---|
| `spec_version` | string | The PortableWeb format version this bundle targets. Format: `"MAJOR.MINOR"`. For bundles conforming to this document, the value is `"0.2"`. |
| `id` | string | The **package identifier**: a globally unique identifier in reverse-domain form (e.g. `"org.example.my-bundle"`). Lowercase, alphanumeric, dots, and hyphens only. Identifies the package and its update lineage. It is **not** a runtime origin, **not** a storage key on its own, and **not** proof of authorship (see Section 6.4.1). |
| `version` | string | The bundle's own version, following Semantic Versioning 2.0 {{SEMVER}} (e.g. `"1.0.0"`). |
| `title` | string | A human-readable title for the bundle (equivalent to Web Application Manifest `name`). Max 200 characters. |
| `entry` | string | The path within the bundle to the HTML file loaded first. MUST end in `.html` or `.htm`. MUST NOT start with `/`. |

## Recommended and Optional Fields

Fields marked (R) are recommended; the rest are optional.

| Field | Type | Description |
|---|---|---|
| `description` (R) | string | A short description of the bundle. Max 1000 characters. |
| `author` (R) | object | An object with `name` (required), `email` (optional), and `url` (optional). |
| `created` (R) | string | When **this version** of the bundle was made, as an ISO 8601 date-time (e.g. `"2026-07-24T00:00:00Z"`). The manifest describes one version, so a new `version` SHOULD carry a new `created`; it is not the date the bundle was first made. It is shown with the version. |
| `icons` (R) | array | Icon declarations (Section 6.5). |
| `permissions` | object | Declared capabilities (Section 6.7). If omitted, all permissions default to their specified default values. |
| `storage` | object or string | Storage declaration (Section 6.6). If omitted, all state is viewer storage. |
| `rights` | object | Copyright and license information (Section 6.8). |
| `viewport` | object | Hints to the viewer for initial window sizing (Section 6.9). |
| `content_type` | string | A hint describing the nature of the content. Recommended values: `"game"`, `"presentation"`, `"book"`, `"simulation"`, `"tool"`, `"report"`, `"visualization"`, `"education"`. |
| `short_name` | string | A short form of the title for constrained UI surfaces (Web Application Manifest `short_name` semantics). Max 30 characters. |
| `lang` | string | Primary language of the manifest's human-readable fields, as a BCP 47 {{BCP47}} language tag. |
| `dir` | string | Base text direction for human-readable manifest fields: `"ltr"`, `"rtl"`, or `"auto"`. |
| `icon` | string | **Deprecated 0.1 form:** path to a single square icon. Still accepted; `icons` takes precedence when both are present. |

### Custom Fields

Authors and tools MAY add their own data to the manifest under a
top-level key that is a reverse-domain name they control (it contains at
least one `.`), for example:

```json
"org.example": { "build": "2026-11-08", "level-pack": "spring" }
```

Field names defined by this specification never contain a `.`, so such
keys cannot collide with future fields. Custom fields are not part of this
specification: they never grant a capability, answer a permission
request, relax the sandbox or make a bundle trusted, since whoever made
the file wrote them. Repackaging tools MUST preserve custom fields
(Section 6.12). The manifest is readable by anyone holding the file, so custom
fields MUST NOT carry secrets.

## The `icons` Array

Each element is an object with
Web Application Manifest {{WAM}} icon
semantics:

| Field | Type | Description |
|---|---|---|
| `src` | string | Package-relative path to the icon resource. MUST resolve within the package boundary. External URLs MUST NOT be used and MUST be rejected. |
| `sizes` | string | Space-separated dimensions (e.g. `"48x48 96x96"`), or `"any"` for scalable formats. |
| `type` | string | The icon's media type (e.g. `"image/png"`, `"image/svg+xml"`). |
| `purpose` | string | Icon purpose hint (e.g. `"any"`, `"maskable"`, `"monochrome"`). |

SVG icons MUST NOT contain script and MUST NOT reference external
resources.

## The `storage` Object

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
| `document` | object | Document data, persisted in the `userdata/` region (Section 5.9). |
| `retained` | object | Viewer storage retained when the bundle is updated (Section 4). |

Each is an object with optional `localStorage` (key patterns: an exact
key, or a prefix with one trailing `*`; `*` elsewhere is literal) and
`indexedDB` (`"database/store"` or `"database/*"`; the database name is
literal) arrays.

```json
"storage": {
  "document": {
    "localStorage": ["entry.*"],
    "indexedDB": ["journal/photos"]
  },
  "retained": { "localStorage": ["ui.*"] }
}
```

- A bare `"*"` (or an empty database name) MUST be ignored and
  SHOULD be reported by validators: it would put credentials into the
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
- Credentials, tokens and session state MUST NOT be declared as
  document data or as retained, nor data fetched with the user's
  credentials as retained. Caches SHOULD NOT be document data.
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

## The `permissions` Object

Permissions are **declared upfront in the manifest, not requested at
runtime.** Any permission not declared is denied. A declaration is the
bundle's maximum capability request, never an automatic grant: a declared
capability is available only if the user allows it, and the user sees
what a bundle declares.

| Permission | Type | Default | Meaning |
|---|---|---|---|
| `internet` | boolean, string, or object | `false` | Allow network access: any request method, request bodies and WebSockets. In object form, an optional `origins` array limits it to those sites (Section 6.7.2). Archival bundles SHOULD keep this `false`. |
| `internet.read`, `internet.write`, `network` | — | — | **Deprecated aliases** of `internet` (the 0.2 drafts' split keys and the 0.1 boolean). Still accepted, and merged into one `internet` declaration (Section 6.7.2). |
| `camera` | boolean or string | `false` | Allow `getUserMedia` video access. String value is the justification shown to the user. |
| `microphone` | boolean or string | `false` | Allow `getUserMedia` audio access. |
| `geolocation` | boolean or string | `false` | Allow the Geolocation API. |
| `clipboard_read` | boolean, string, or object | `false` | Allow reading the clipboard programmatically (`navigator.clipboard.readText()` / `read()`). Pasting by a user action (keyboard, menu) never requires it. |
| `clipboard_write` | boolean | — | **Accepted, no effect.** Writing text to the clipboard in response to a user activation is available to every bundle, as on the Web; the user is never asked for it. |
| `notifications` | boolean, string, or object | `false` | Allow showing system notifications through the `Notification` API **while the bundle is open**; none appear once it is closed, and each identifies the bundle (its name and icon). |
| `nearby` | boolean, string, or object | `false` | Allow exchanging messages with pwebs on nearby devices (`navigator.portableweb.nearby`) — without the internet. Any pweb naming the same service meets (default: the bundle's own `id`); each side learns the other's declared `id`, `version` and `title` and decides whom to accept. To be defined in a companion specification. |
| `fullscreen` | boolean | `true` | Allow the Fullscreen API. Default-on because of low risk. |
| `peers` | boolean | `false` | Allow inter-bundle communication via local channels. Defined in the companion COMMS specification. |
| `storage` | string | `"isolated"` | **Deprecated 0.1 form** of the storage declaration; see Section 6.6. |

Web-platform features that need no declaration (for example the screen
wake lock and speech synthesis) are a matter of the runtime profile, not
the manifest. Speech *recognition* never sends audio to a remote service
outside the bundle's declared `internet` access.

There is deliberately no read-only network permission: any permitted
request — including a safe-method request such as an HTTP GET — can carry
data encoded in its URL. The meaningful limit is **which sites** a bundle
may reach (Section 6.7.2), not which methods it may use.

### Required and Optional Declarations

Every declaration is **optional** by default: if the capability is denied
or unimplemented, the bundle still opens and the capability fails with the
standard web-platform denial for that API (`NotAllowedError`, rejected
fetch, etc.) — no novel error types. Authors are expected to handle these
ordinary failure paths.

A bundle MAY mark a permission as **required** using object form:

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

### The `internet` Site List

```json
"internet": {
  "justification": "Loads and saves your issues",
  "origins": ["api.github.com", "https://*.githubusercontent.com",
              "http://localhost:8080"]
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

### Page Interface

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
  in the PortableWeb authoring guide {{AUTHORING}} until a companion specification defines
  it normatively.

## The `rights` Object

| Field | Type | Description |
|---|---|---|
| `copyright` | string | Human-readable copyright notice (e.g. `"© 2026 Jane Doe"`). |
| `license` | string | An SPDX license identifier {{SPDX}} (e.g. `"MIT"`, `"CC-BY-4.0"`, `"CC0-1.0"`, `"proprietary"`). |
| `license_url` | string | URL to the full license text. |
| `contact` | string | Contact for licensing inquiries. |

## The `viewport` Object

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

## Example: Minimal Valid Manifest

```json
{
  "spec_version": "0.2",
  "id": "org.example.minimal",
  "version": "1.0.0",
  "title": "Minimal Example",
  "entry": "index.html"
}
```

## Example: Full Manifest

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
    { "src": "assets/icon.svg", "sizes": "any",
      "type": "image/svg+xml" },
    { "src": "assets/icon-192.png", "sizes": "192x192",
      "type": "image/png" }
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
    "camera": { "required": false,
                "justification": "Attach photos to entries" },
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

## Validation

Tools SHOULD validate manifests against the schema before a bundle is
shared. A versioned, formal JSON Schema document for this
manifest will be published at
`https://portableweb.org/spec/manifest.schema.json`, alongside reference
bundles, invalid test bundles, and a conformance test suite.

Unknown top-level manifest fields are ignored, and repackaging tools
SHOULD preserve fields they do not understand.

# Packaged Resource References

Content inside a bundle addresses packaged resources by package-relative
references, such as `assets/logo.png` or `./scripts/app.js`. How a viewer
surfaces packaged resources to its web engine is not defined by this
document; any internal URL it uses is not a stable identifier, and
bundle content MUST NOT contain internal viewer URLs (such as `pweb:`
URLs) as references.

# Interoperability Considerations

PortableWeb bundles are ZIP-based containers with a manifest that identifies
the package structure, entry resource, declared capabilities, and packaged
resources.

Bundles MUST use UTF-8 for manifest data and resource identifiers, and
resource paths are case-sensitive, package-relative paths (Section 5.3).

Bundles may contain common web resource formats including HTML, CSS,
JavaScript, JSON, images, fonts, audio, and video. Rendering of optional
web platform features, media codecs and device APIs varies between web
engines. Bundle authors SHOULD use widely supported web standards and
SHOULD declare requested capabilities in the manifest. Unknown
manifest fields are ignored, and repackaging tools SHOULD preserve
them.

A bundle SHOULD work from the resources it contains alone, unless its
manifest declares network access and the user allows it.

# Security Considerations

PortableWeb files may contain active web content including HTML, CSS,
JavaScript, WebAssembly, and other resources, and are treated as untrusted
content.

## Sandboxed Execution

A bundle runs in a sandbox: it has no access to the host, local files,
device APIs, credentials, cookies, other bundles or the network except
what its manifest declares and the user allows. It cannot register Service
Workers or run after it is closed.

## Permission Model

A manifest's declared capabilities are a request, not a grant: anything
undeclared is denied, and a declared capability is available only if the
user allows it. A `required` marking (Section 6.7) changes what the
user is told, never what the bundle is granted.

## Identity and Copy Semantics

Bundles are freely copyable files. The manifest `id` is a claim, not proof
of authorship: a copy, or another bundle reusing an `id`, shares nothing
with the original's sign-ins, storage or permissions.

## Credentials and Tokens

Credentials, OAuth tokens, API keys, and similar secrets MUST NOT be
embedded in a portable `.pweb` file, including its user-data region —
copying or sharing the file would ship the secrets with it. Keep them in
viewer storage (keys not listed in `storage.document`).

## Confidentiality and Integrity

The container format itself provides no confidentiality, integrity, or
authentication. Where these properties are required, they SHOULD be
provided externally (e.g., HTTPS during transport, OS file protections, or
cryptographic signing). Cryptographic signing of bundles is defined in the
companion `SIGNING` specification; signature scope follows Section 5.9.

## ZIP Container Security

The validation rules of Section 5.3 protect against decompression bombs and
excessive resource use; duplicate, ambiguous or normalization-equivalent
names; absolute paths and path traversal (`../`); symbolic links and
platform-specific path handling; and mismatches between ZIP metadata and
content. Archives that break them are not opened.

## User Data in Shared Files

A bundle with document data carries its user's data inside the file, so
sharing the file shares that data; a copy without the user-data region is
the application alone. A shared file carries no superseded or deleted user
data (Section 5.9.2).

# IANA Considerations

## Media Type Registration

The `application/vnd.portableweb+zip` media type described in this section
has been registered with IANA in the vendor tree per {{RFC6838}}
(registration date 2026-07-21) and is listed
in the IANA Media Types registry at
<https://www.iana.org/assignments/media-types/application/vnd.portableweb+zip>.
The registration template below is retained for reference and reflects the
registered entry. This revision makes no changes to the registration and
requests no IANA action.

Type name:
: application

Subtype name:
: vnd.portableweb+zip

Required parameters:
: None.

Optional parameters:
: None.

Encoding considerations:
: Binary.

Security considerations:
: See Section 9 of this document.

Interoperability considerations:
: See Section 8 of this document.

Published specification:
: This document.

Applications that use this media type:
: PortableWeb viewer applications, authoring tools, packaging tools,
  validation tools, document-management systems, file managers, web servers,
  content-distribution systems, and AI content generation tools that create,
  distribute, inspect, validate, store, or render PortableWeb packages.

Fragment identifier considerations:
: Fragment identifier semantics are not defined by this registration for the
  PortableWeb container as a whole. Fragment identifiers within packaged
  resources are interpreted according to the rules of the individual resource
  media type. If a future version of this specification defines
  PortableWeb-specific fragment identifier syntax, this registration will be
  updated.

Additional information:

: Magic number(s): `50 4B 03 04` (PK\\003\\004)

: File extension(s): `.pweb`

: Macintosh file type code: N/A

: Object Identifiers: N/A

Person to contact for further information:
: Omprakash Selvaraj, maintainer@portableweb.org

Intended usage:
: COMMON

Restrictions on usage:
: None.

Author:
: Omprakash Selvaraj

Change controller:
: Omprakash Selvaraj

--- back

# Changes from Version 02
{:numbered="false"}

Version 02 refreshed version 01 without technical changes. The changes
below are relative to both. The format version advances from 0.1 to 0.2;
because the format is pre-1.0, breaking corrections are permitted
(Section 5.11) and are marked.

- Title: now "Container and Manifest for Portable Web Application
  Documents"; a bundle is a Portable Web Application Document
  (Section 2). The format's name is unchanged.
- Registration: the `application/vnd.portableweb+zip` media type is
  registered with IANA (2026-07-21); Section 10 records it.
- Positioning: a "Relationship to Existing Technologies" section
  (Section 3) positions the format against EPUB, W3C MiniApp Packaging,
  Web Application Manifest, Web Bundles, Isolated Web Apps, hosted PWAs,
  and native packages.
- Copies, identity, and updates (Section 4): the package identifier is a
  claim, not proof of authorship; copies share no viewer-held state; the
  application digest is defined; an update keeps the user's document data
  and clears other viewer storage except keys both versions declare
  retained. **Breaking correction:** the package identifier alone no
  longer identifies a running bundle's state. How viewers keep and update
  bundles is left to them.
- Container (Section 5): validation is MUST-level (**breaking
  correction** from SHOULD in -01), with NFC duplicate rejection,
  encrypted-entry, UTF-8-flag, header-agreement, overlap and size/CRC-32
  rules and the limits bundles should stay within; ZIP64; STORED and
  DEFLATE only; file extension, media type and magic bytes are
  candidate-identification hints. The container is divided into an
  immutable application region and a user-data region under the newly
  reserved `userdata/` path, with its layout (`store.json`,
  content-addressed `blobs/`) and two forms of saved changes (full
  rewrite and append commit with a commit record); a shared file is a
  full rewrite. Signatures cover the application region only.
- Versioning (Section 5.11): pre-1.0 revisions may make documented
  breaking corrections; the archival guarantee applies from 1.0 onward
  (**breaking correction**).
- Manifest (Section 6): `spec_version` is `"0.2"`; `icons` array with Web
  Application Manifest semantics (`icon` deprecated); `short_name`,
  `lang`, `dir`; `created` dates the version; custom fields under
  reverse-domain keys; a top-level `storage` declaration (document data
  saved in the file, retained storage kept on update, `"none"`)
  replacing `permissions.storage`; one `internet` permission with an
  optional `origins` site list (`network`, `internet.read`,
  `internet.write` remain deprecated aliases); permission object form
  with `required` and `justification`; `clipboard_read`,
  `clipboard_write` (accepted, no effect), `notifications` while open,
  `nearby`; `viewport.orientation`; the page interface
  `navigator.portableweb` (`app`, `viewer`, `nearby`) is listed.
- Security (Section 9): credentials never in the file, copies and
  impostors share nothing, user data in shared files, ZIP safety.

# Changes from Version 00
{:numbered="false"}

The following changes were made in revision -01:

- The format's full name, "Portable Web Content Format
  (PortableWeb)", is now
  introduced explicitly on first use in the document title, abstract,
  Introduction section, and Terminology section. Subsequent references
  throughout the document continue to use "PortableWeb" as the short form.

- A formal terminology entry for
  "Portable Web Content Format (PortableWeb)"
  has been added to Section 2 to establish the short-form usage.

- The keyword list has been updated to include
  "portable web content format" for improved discoverability.

- Editorial clarifications throughout; no normative changes.

# Acknowledgments
{:numbered="false"}

The PortableWeb container format draws on conventions established by EPUB 3
{{EPUB3}} for the `mimetype` entry and ZIP-based packaging, and on the
broader web platform standards ecosystem for the runtime model. The author
thanks the IANA media types reviewer and the W3C Portable Web Content Format
Community Group participants for their feedback on early drafts of this
specification.
