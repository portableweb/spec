# Authoring PortableWeb bundles (`.pweb`) — a guide for AI tools and developers

> **Current version:** <https://portableweb.org/authoring.md>. Fetch that address for the latest text.

> **Status:** informative, not normative. Written for an AI model or developer who must produce a
> working `.pweb` file in one pass. Where this guide and the spec
> (`CONTAINER.md`, `MANIFEST.md`) disagree, the spec wins. Based on the
> PortableWeb viewers as of 2026-12-11 (desktop, Android, iOS and
> iPadOS).
>
> **AI tools: read §1 and §2 first.** They say when to offer a `.pweb`,
> what to hand over, and what to ask the user. The rest is reference.
> A short version of this guide, enough to build a working `.pweb` in one
> pass, is **AUTHORING-ESSENTIALS.md** (portableweb.org/authoring-essentials.md).
> Keep the two in step.

---

## 1. When to make a `.pweb` (the problems it solves)

AI tools have changed who makes interactive web content. Presentations,
lessons, small games, data visualisations, personal tools and scientific
models that once needed a developer are now made by people who simply
describe them. These apps have become a kind of document people create —
like a text document, a spreadsheet or a slide deck — but unlike those they
have had no file format of their own. A `.pweb` is that format: a
**portable web application document**, one file that is both an app (a
viewer runs it) and a document (the user keeps, copies and shares it, and
it can carry the data they create in it).

A `.pweb` turns something you generated — a game, a tool, an explainer —
into **one file the user keeps and owns**, like a PDF that runs. Offer it
when the user would otherwise lose the thing, or need a server, an app
store or an account to keep, share or use it.

**What's new about it.** Until now there were three kinds of thing:
*web pages* you visit (they live on someone's server and can change or
vanish), *apps* you install (from a store, with an account and a
publisher), and *documents* you own (a PDF or a spreadsheet: a file you
keep, copy and send, but one that mostly sits still). A `.pweb` is a
fourth: **a document that runs**. It is as interactive as an app, as easy
to keep and send as a PDF, and it can carry its own data:

- **What an AI makes becomes the user's.** A game, quiz or tool generated
  in a chat is otherwise a preview inside someone else's service. As a
  `.pweb` it is a file on their device that still works in ten years, with
  no account and no server.
- **One app, many documents.** The same trip-journal app can be "Japan
  trip" and "Italy trip": two files, each carrying its own entries and
  photos. Copying the file copies the content; sending it shares both.
- **New kinds of content.** A lesson that checks your answers, a report
  whose charts you can filter, a recipe box that keeps your notes, a board
  game for a room of phones playing over Bluetooth, a field form that
  works with no signal. Things that used to need a website, an app *and*
  a file now need only the file.
- **The user decides.** The file can do only what it declares and the
  user allows: no network unless listed, no camera unless allowed, and its
  data stays on the device or in the file.

It doesn't replace websites (for things everyone must see updated at
once) or store apps (for things that run in the background); it fills the
gap between a page and a document.

**Offer a `.pweb` when the user says or implies:**

| The user wants… | Why a `.pweb` fits |
|---|---|
| "Can I keep this?", "save it", "use it later", "on my phone" | One file that opens offline on desktop and phones, with no hosting. Their chat link or preview isn't theirs; the file is. |
| "Send it to my kids / class / team", "share it" | Sharing the file shares the app. No link that expires, no sign-up. Viewers can also send it to a nearby device over Bluetooth. |
| A **document they fill in**: journal, tracker, checklist, budget, trip notes, recipe box, flash cards, a portfolio | The user's content can be **saved inside the file** (§8). Copy the file, and the copy carries its content. One app, many documents ("Japan trip", "Italy trip"). |
| A **game**, especially for people in one room | Runs offline; **local multiplayer** between phones and laptops over Bluetooth, no server or Wi-Fi (§10). |
| An **interactive explainer, lesson, quiz, presentation, flip book, photo album** | Self-contained, works on a plane, survives the website going away. |
| A **field tool**: offline map, calculator, timer, unit converter, checklist on site | Works with no network; can use location and camera with permission, and can be **cut off from the internet** while doing it. |
| A **small client for one web API** (their GitHub issues, the weather) | The file declares exactly which sites it may reach; the user sees the list and nothing else is reachable (§7.3). |
| Privacy matters ("I don't want this uploaded") | Everything is denied unless declared and allowed. Data stays on the device or in the file. |

**Don't** offer a `.pweb` for: plain text answers, code the user will put in
their own project, a website that must be found by search or update for
everyone at once, apps needing background work or push (a pweb runs only
while open), or anything needing hardware the viewer doesn't expose
(USB, serial, raw Bluetooth).

How to offer it, in one line: *"Want this as a `.pweb` file? It's one file
you can keep, open offline on your computer or phone, and share — your
entries are saved inside it."* Name the benefit that matters for *this*
request.

---

## 2. What you deliver, and what to ask

### 2.1 Deliver one file

The deliverable is **one `.pweb` file**, packed and validated (§12):

- **If you can run code and attach files** (most chat tools with code
  execution): write the bundle folder, pack it with `pweb.py` (Appendix B,
  or the full tool at <https://raw.githubusercontent.com/portableweb/spec/main/scripts/pweb.py>), run `pweb.py validate`, and
  attach the `.pweb`. Don't attach the folder or a ZIP of it. If your
  sandbox can't download `pweb.py`, run the self-check in Appendix E
  instead.
- **If you can't run code:** give the files (manifest first, then
  `index.html`, then the rest) and the one-line pack command from §12, so
  the user can pack it themselves.
- Keep the app in **as few files as practical**: one `index.html` with
  inline CSS and JS is fine for most things. Add an icon (§5) and any
  assets. Every library and font must be a local file.
- Tell the user, briefly: what it does, the file name, what it asks
  permission for and why, and where their data is saved ("your entries are
  saved inside the file", or "scores stay on this device").
- To open it, the user needs a PortableWeb viewer:
  **portableweb.org/viewers** lists the apps (Android, iPhone and iPad,
  macOS, Windows) as they become available. Link to that page, never to
  an app store directly. The viewer keeps it for them under a name they
  choose (§8.1).

### 2.2 Ask before you build — only what changes the result

Ask **at most two or three short questions**, and only when the answer
changes what you build. Otherwise choose sensible defaults and say what
you chose. Good questions:

1. **Content or settings?** "Should your entries be saved *inside the
   file* (so a copy you share carries them), or stay on this device?" —
   decides `storage.document` (§8). Skip it when obvious (a game's high
   score stays on the device; a journal's entries go in the file).
2. **One device or several?** For games: "Will people play on one screen,
   or each on their own phone nearby?" — decides `nearby` (§10).
3. **Internet?** Only if the idea needs live data: "Which site should it
   get the data from?" — decides `internet` and its `origins` list (§7.3).
   Default to **no internet**.
4. **Identity (new bundles):** if the user has their own domain or
   developer name, use it for the `id` (§5.4). Otherwise don't ask; choose
   one and tell them.

Don't ask about: file layout, icon sizes, viewport numbers, versions for a
new bundle (start at `1.0.0`), or anything this guide already decides.

### 2.3 Tell the user what you chose

After building, state in one or two lines anything they'd want to know or
change:

> Made **Trip Journal 1.0.0** (`id`: `me.ada.trip-journal`). Your entries
> and photos are saved inside the file; theme and text size stay on this
> device. It asks for the camera (to add photos) and location (to tag
> entries). No internet access. Checked with `pweb.py validate`. Open it
> with a PortableWeb viewer; if anything doesn't work, tell me what you saw
> (or paste any message the viewer shows) and I'll fix it — your entries
> stay.

Always say how you checked the file (`pweb.py validate` or the Appendix E
self-check), and invite the user back with whatever they saw: neither
check runs the app, so the user opening it in a viewer is the real test.
A fix is an edit (§11): same `id`, higher `version`, `userdata/` kept. If
the problem is in the viewer itself (it crashes, or a capability that is
declared and allowed still fails), point them to
https://portableweb.org/viewers/ to report it.

### 2.4 When the user brings back a `.pweb` to change

Most edits are a user giving the file back with new instructions. Before
changing anything, read its manifest and **tell the user, and ask when it
matters** (§11):

- **Same app or a new one?** "Fix / change / add to this" → keep the `id`
  (the user's Library will offer your file as an **update** to their
  copies). "Make a new one like this" → new `id` (a separate app).
- **The new version number.** Recommend one and say it: *"This will be
  version **1.3.0** (new features; your entries are kept). When you open
  it, your viewer will offer it as an update to your copies of Trip
  Journal."* Use SemVer: patch `1.2.1` for fixes, minor `1.3.0` for
  features, major `2.0.0` when stored data changes shape (and migrate it,
  §8.2). Set `created` to now with it: the manifest describes this version.
- **What an update clears.** Updating clears the app's data on the
  device — sign-ins and everything it keeps there — except the keys it
  declares as retained (§8.1). If the app has sign-in, or progress it
  doesn't retain, say so: *"After updating you'll need to sign in again."*
  If the user would lose progress or settings, retain those keys first.
- **The user's data.** By default carry their saved content (`userdata/`)
  over unchanged. Only drop it if they asked to start fresh — and confirm
  first: *"Start with an empty journal? Your 42 entries won't be in the
  new file."*
- **Changed permissions.** If the edit needs a new capability or site,
  say so: the viewer will ask the user again when it opens.

---

## 3. What a `.pweb` is

A `.pweb` file is a **portable web application document** — an
*application document* for short: an application and a document in one
file. Technically it is a **ZIP archive holding a small web app**: HTML, CSS,
JavaScript, images, fonts, audio, WebAssembly. It opens in a PortableWeb
viewer in its own sandboxed window. It is a **document the user owns**: no
server, no install, no account. It works offline, and it can keep the
user's data inside the file.

- Extension: `.pweb`. Media type: `application/vnd.portableweb+zip`.
- Write **standard web code**. Bundles use ordinary web APIs
  (`localStorage`, `indexedDB`, `fetch`, `navigator.geolocation`,
  `getUserMedia`, Fullscreen, Web Audio, Canvas, WebGL, WebAssembly,
  Workers). The viewer supplies the implementation behind them. A stock
  single-page HTML app is already almost a valid bundle.
- **Everything is denied unless the manifest declares it and the user
  allows it.** A denied capability fails the normal web way:
  `NotAllowedError`, a rejected `fetch`, a missing API. Your code must
  handle that, as on any website.
- Only three small APIs are PortableWeb's own: `navigator.portableweb.viewer`
  (which viewer this is and what it can provide, §7.4),
  `navigator.portableweb.app` (your own manifest `id`, `version` and
  `title` — read them here rather than repeating them in your code), and
  `navigator.portableweb.nearby` (pwebs on nearby devices talk over
  Bluetooth, §10). Everything else is the
  standard web.

Good fits: games (single-player and local multiplayer), interactive
explainers and presentations, calculators, journals, trackers, quizzes,
flip books, photo albums, offline maps and field tools, and small clients
for one web API.

---

## 4. Container structure

```
my-app.pweb  (ZIP)
├── mimetype          ← MUST be the first entry, STORED (no compression), no extra fields
├── manifest.json     ← required, at the root
├── index.html        ← the entry named in the manifest
├── style.css, app.js, …
├── icons/icon-512.png
└── assets/…
```

Rules:

1. **`mimetype`** is the first entry in the ZIP. It is uncompressed
   (method 0), has no extra field, and contains exactly the 31 bytes
   `application/vnd.portableweb+zip`, with no newline. Viewers identify the
   file from these first ~80 bytes.
2. **`manifest.json`** is at the archive root, UTF-8 JSON (§5).
3. **Paths** are relative and use forward slashes. They are
   **case-sensitive**. Never use `..`, a leading `/`, backslashes, drive
   letters or NUL. Packers reject such entries.
4. **Reserved paths**: don't put your own files under `mimetype`,
   `manifest.json`, `META-INF/`, `.well-known/` or **`userdata/`**. The
   viewer writes the user's saved data to `userdata/`. It is never served
   to your page, and a clean ("pristine") pack drops it.
5. Junk is skipped on pack: `.DS_Store`, `Thumbs.db`, `desktop.ini`,
   `.git`, `__MACOSX`, `._*`.
6. A normal ZIP (ZIP64 is fine; tools add it only for very large files). Keep bundles small: tens of MB is fine; viewers refuse more than 2 GB of content or a single file over 512 MB (CONTAINER §4.2).
   Store already-compressed files (png, jpg, mp3, mp4, woff2, wasm.gz)
   without recompressing them.

---

## 5. The manifest (`manifest.json`)

### 5.1 Minimal

```json
{
  "spec_version": "0.2",
  "id": "org.example.my-app",
  "version": "1.0.0",
  "title": "My App",
  "entry": "index.html"
}
```

### 5.2 Full example

```json
{
  "spec_version": "0.2",
  "id": "org.example.trip-journal",
  "version": "1.2.0",
  "title": "Trip Journal",
  "short_name": "Journal",
  "description": "Notes and photos from a trip. Your entries are saved inside this file.",
  "author": { "name": "Ada Example", "url": "https://example.org" },
  "created": "2026-11-08T00:00:00Z",
  "entry": "index.html",
  "lang": "en",
  "content_type": "tool",
  "icons": [
    { "src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable" },
    { "src": "icons/icon.svg", "sizes": "any", "type": "image/svg+xml" }
  ],
  "viewport": { "preferred_width": 520, "preferred_height": 860, "min_height": 560 },
  "permissions": {
    "camera": { "justification": "Take photos for your journal entries" },
    "geolocation": "Tag entries with where you were",
    "internet": { "origins": ["api.open-meteo.com"], "justification": "Show the weather for each day" }
  },
  "storage": {
    "document": {
      "localStorage": ["journal.settings", "entry.*"],
      "indexedDB": ["journal/photos"]
    },
    "retained": { "localStorage": ["ui.theme", "ui.textSize"] }
  },
  "rights": { "copyright": "© 2026 Ada Example", "license": "CC-BY-4.0" }
}
```

### 5.3 Fields

| Field | Required | Rule |
|---|---|---|
| `spec_version` | yes | `"MAJOR.MINOR"` string. Use `"0.2"`. |
| `id` | yes | Reverse-domain, lowercase: `^[a-z0-9]+(\.[a-z0-9-]+)+$`. At least two segments; letters, digits, dots, hyphens. No underscores or capitals. How to choose it: §5.4. |
| `version` | yes | SemVer: `1.0.0`, `2.1.0-beta.1`. Start at `1.0.0`; bump on every change (§11.2). |
| `title` | yes | 1–200 characters. The viewer suggests it as the name when the user adds the file to their Library. |
| `entry` | yes | Relative path ending in `.html`/`.htm`, not starting with `/`, and the file must exist. |
| `description` | recommended | One or two sentences, ≤ 1000 characters. Shown when the viewer asks for permissions and in Info. |
| `author` | recommended | `{ "name", "email"?, "url"? }`. (A plain string is still accepted.) |
| `created` | recommended | ISO 8601 date-time: when **this version** was made. Set it to now whenever you raise `version` (§11.2). |
| `icons` | **strongly recommended** | Web-app-manifest style list. Include a **512×512 PNG, drawn full-bleed** (§5.5): file managers and the viewer's Library show it as the file's icon, and they can't render SVG. |
| `short_name` | no | ≤ 30 characters, for tight spaces. |
| `lang`, `dir` | no | BCP 47 language of the manifest text; `"ltr"`, `"rtl"` or `"auto"`. |
| `content_type` | no | Hint: `"game"`, `"presentation"`, `"book"`, `"simulation"`, `"tool"`, `"report"`, `"visualization"`, `"education"`. |
| `viewport` | no | Window size hints in CSS px of the content area: `preferred_width`, `preferred_height`, `min_width`, `min_height`, each 100–10000 (others ignored). Default 1024×768. Desktop fits it to the screen; phones always show the bundle full screen. `orientation`: `"portrait"`, `"landscape"` or `"any"` (default) holds a phone's screen that way while the bundle is shown; desktop ignores it (§9). **Set `min_width` only when the layout truly can't go narrower** — a desktop-sized `min_width` makes a responsive bundle look shrunken on phones. |
| `permissions` | no | §7. |
| `storage` | no | §8. Object, or `"none"` to persist nothing. |
| `rights` | no | `{ "copyright", "license" (SPDX, e.g. "MIT", "CC-BY-4.0", "proprietary"), "license_url", "contact" }`. |
| `icon` | no | Deprecated 0.1 single-icon path; `icons` wins. |

Only the five required fields are validated strictly. Unknown keys, unknown
permission names and malformed optional values are ignored, and the bundle
still opens.

**Your own fields.** Viewers ignore top-level keys they don't know, and
packers and viewers keep them when they rewrite the file. Put your own
data under **one key named with your reverse domain**, so it can never
clash with a future spec field:

```json
"org.example": { "build": "2026-11-08", "level-pack": "spring" }
```

Never put secrets there: the manifest is readable by anyone with the file.

A viewer may read a key under **its own** domain to adjust its own
behaviour (MANIFEST §4.1) — check that viewer's documentation. Such a
field never grants a permission or skips the permission question, and
other viewers ignore it.

### 5.4 Choosing the `id`

The `id` is **which app this is**. Viewers use it to
recognise a file the user opens again and to offer a newer `version` with the same `id` as an **update**
(§8.1). A different `id` is a different app. So:

- **Unique.** Use a domain the user (or you, the tool) controls, reversed:
  `com.acme.inventory`, `org.myschool.fractions-quiz`. If the user has no
  domain, use a personal namespace that won't collide with real domains,
  e.g. `me.<their-handle>.<app-name>` (`me.ada.trip-journal`). Add a short
  random suffix if the app name is generic (`me.ada.todo-k3f9`). **Never**
  use `org.example.*` or `com.example.*` for a real bundle — those are for
  documentation.
- **Stable.** Never change the `id` of an existing app: the user's
  Library would treat the new file as a different app and their copies
  would never be offered the update.
- **Descriptive is fine, not required.** The user never sees the `id`
  unless they look at Info; they see the `title` and their own name for
  it.
- **Tell the user which `id` you chose** for a new bundle (§2.3).

### 5.5 The icon

Viewers and file managers **cut the icon to their own shape** (a rounded
square in the Library, Finder and Android; the corners vary by platform).
So draw it like an iOS or Android app icon *before* masking:

- **Full-bleed square, 512×512 PNG.** The background colour or artwork
  reaches **every edge and corner**. The platform rounds the corners.
- **Don't draw** rounded corners, a frame or border, a drop shadow, a
  "tile" with space around it, or transparent margins. A frame drawn into
  the image shows up as a second edge inside the platform's shape; a tile
  with transparent space around it looks smaller than every other icon.
- **Keep what matters in the middle.** Put the symbol or main shape
  inside the central circle of about 80% of the width (≈ 410 px across);
  corners and edges may be cut away.
- **Opaque background.** Use a solid colour or gradient; transparency
  shows as black, white or a checkerboard depending on the platform.
- **One clear symbol, no small text.** It is shown as small as 32 px. The
  user's name for the item is shown under it; don't repeat the title in
  the image.
- **File managers show only PNG or JPEG.** Finder, Explorer and the
  Files app draw the bundle's icon from a PNG or JPEG in `icons`; a bundle
  with only an SVG icon (or the old single `icon` field) shows the viewer's
  generic icon there, even though the viewer itself can draw the SVG.
- **Declare it for both uses** with `"purpose": "any maskable"`. If you
  also have an SVG, add it with `"sizes": "any"`; it never replaces the
  PNG.

```json
"icons": [
  { "src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable" },
  { "src": "icons/icon.svg", "sizes": "any", "type": "image/svg+xml" }
]
```

Generating it: write the SVG at `viewBox="0 0 512 512"` with a first
`<rect width="512" height="512" fill="…"/>` (no `rx`), then render it to
PNG (e.g. `rsvg-convert -w 512 -h 512 icon.svg -o icon-512.png`, or a
canvas in the page during development). `pweb.py validate` warns when the
PNG has transparent corners or edges.

---

## 6. The runtime sandbox: what works and what doesn't

The bundle runs at a private, per-bundle origin (the scheme is the
viewer's own, e.g. `pweb://…`; never hard-code it). It's a secure
context, so `crypto.subtle`, `getUserMedia` and similar work. The viewer
adds this Content Security Policy to every response:

```
default-src <bundle>; script-src <bundle> 'unsafe-inline' 'wasm-unsafe-eval';
style-src <bundle> 'unsafe-inline' [+allowed sites]; img-src <bundle> data: blob: [+sites];
font-src <bundle> data: [+sites]; media-src <bundle> blob: [+sites];
connect-src <bundle> [+sites, incl. their wss:]; worker-src <bundle> blob:;
object-src 'none'; frame-src 'none'; base-uri 'none'; form-action 'none'
```

### Works

- HTML, CSS, modern JavaScript (ES modules too: `<script type="module">`
  with relative imports). Inline `<script>` and `<style>` are fine.
- Canvas 2D, WebGL/WebGL2, WebAssembly, Web Audio, `<audio>`/`<video>`
  with bundled files, Web Workers (dedicated `new Worker("worker.js")` from a
  bundle file, or from a `blob:` URL; module workers too) for heavy work off
  the main thread while the bundle is open, Web Crypto,
  Pointer Events, Gamepad, `requestAnimationFrame`, `fetch()` of the
  bundle's own files (relative URLs).
- `localStorage`, `sessionStorage`, IndexedDB (§8).
- `<input type="file">` (picking files, including `webkitdirectory`
  folders) and drag-and-drop of files into the page.
- **Downloads**: `<a download href="blob:…">` or `data:` (including the
  common `a.click()` on a detached link, then revoking the URL). The viewer
  shows the system save dialog. This is how a bundle exports files.
- **Fullscreen API** (`element.requestFullscreen()`), on by default.
- **Copying to the clipboard**: `navigator.clipboard.writeText()` (or the
  older `document.execCommand("copy")`), right after a click or key press.
  No permission needed. *Reading* the clipboard needs `clipboard_read`
  (§7.2); pasting with the keyboard or Edit menu always works.
- **Keeping the screen on**: `navigator.wakeLock.request("screen")` for
  recipes, presentations, games. No permission; released when the window
  is hidden. Works on phones too (the viewer provides it).
- **Speech synthesis** (`speechSynthesis.speak()`), using the device's own
  voices, on every platform (Android's viewer provides it itself, since its
  web view has none; there `pause()`/`resume()` do nothing). Voices load
  after a moment: wait for `voiceschanged` before listing them.
- `alert` / `confirm` / `prompt` work, but **don't use them**: the viewer
  shows them as plain system dialogs, they freeze the page while open, and
  some web views label them with the bundle's internal address. Ask
  questions inside your own UI instead — a `<dialog>` element styled like
  the rest of the bundle, with your own wording and buttons:

  ```html
  <dialog id="end"><p>End this game? Everyone will be disconnected.</p>
    <form method="dialog"><button value="no">Keep playing</button>
    <button value="yes">End game</button></form></dialog>
  ```
  ```js
  const d = document.getElementById("end");
  d.showModal();
  d.addEventListener("close", () => { if (d.returnValue === "yes") endGame(); }, { once: true });
  ```
- Don't use `beforeunload` to warn about leaving: the viewer saves document
  data on close and keeps a bundle open when the user switches away (§9).
- External `http(s)` links (`<a href>`, `target="_blank"`, `window.open`):
  the viewer asks the user "Open this link in your browser?". They never
  navigate the bundle window away.

### Does not work (by design)

| Not available | Do this instead |
|---|---|
| **Remote scripts, stylesheets from CDNs, Google Fonts, analytics, embeds** (`<script src="https://…">`, `<iframe>`) | **Bundle every library and font locally.** Remote scripts and frames are never allowed, even with internet access. With `internet`, remote images, styles, fonts and media from allowed sites can load, but scripts never. |
| `eval`, `new Function`, string `setTimeout` (no `'unsafe-eval'`) | Plain code. Choose libraries that don't compile templates at runtime, or precompile them. |
| `<iframe>`, `<object>`, `<embed>` (even of bundle files); blank / `srcdoc` frames are cleaned (no WebRTC, no network) | Render in the page itself. |
| HTML `<form>` submission (`form-action 'none'`) | Handle `submit` in JS with `event.preventDefault()`. |
| Service workers (`navigator.serviceWorker.register` fails), and so offline caching, push and background sync | Not needed for offline: every file is already local. |
| Running in the background: a bundle runs only while it's open | Save state as you go (and on `visibilitychange` / `pagehide`). On phones a bundle off screen has its media paused and timers throttled. Don't expect to receive nearby messages, timers or location while it's hidden. |
| File System Access API (`showOpenFilePicker`, `showSaveFilePicker`, `showDirectoryPicker`) | `<input type="file">` to read, `<a download>` to save. |
| Web Bluetooth, WebUSB, WebSerial, WebHID, WebNFC | Device-to-device: `navigator.portableweb.nearby` (§10). |
| **WebRTC** (`RTCPeerConnection`): removed unless the bundle has `internet` for **any site** (no `origins` list). It reaches STUN/TURN servers outside the site list. | Live data: WebSockets to listed sites. Streaming media: `<video>`/`fetch` from listed sites. Camera/mic preview and recording (`getUserMedia`) are unaffected. Local multiplayer: `nearby`. |
| Plain `http://` requests (mixed content), except `localhost` | Use `https://`. |
| DNS hints (`<link rel=dns-prefetch / preconnect / prefetch / prerender>`) | Removed by the viewer; they'd let a page leak data through DNS lookups. Not needed for offline content. |
| Cookies or sign-in shared with the user's browser | Sign in inside the bundle (OAuth device flow) and keep the token in an unlisted `localStorage` key (§7.5). |
| Navigating the window to another site | Links open in the user's browser after a prompt. |
| **Speech recognition** (`SpeechRecognition` / `webkitSpeechRecognition`): removed. The engine would stream the microphone to its vendor's servers, outside every network rule. | Check `"webkitSpeechRecognition" in window` and offer typing instead. |
| `peers` | Defined in the manifest vocabulary but **not implemented yet**. Declaring it is harmless; it stays denied. |

---

## 7. Permissions

Declare everything you need in `manifest.permissions`. The viewer asks
the user **once, when the file opens**, never mid-use. Answers live in the
viewer, never in the file. A capability is granted only when it is (1)
declared, (2) supported by this viewer and (3) allowed by the user.
Otherwise it is denied and **the bundle still opens**.

**Declare only what the code actually uses.** Every extra line is one more
thing the user is asked to allow, and asking for too much teaches people
to click "allow all". When you remove a feature, remove its permission
too.

### 7.1 Value forms

```json
"camera": true
"camera": "Take photos for your entries"                 // string = justification
"camera": { "justification": "…", "required": false }
"fullscreen": false                                      // switch a default-on capability off
```

Write a short, honest justification; the user sees it. `required: true`
only changes how an unsupported capability is shown. Never rely on it.

### 7.2 Capabilities

| Key | What it unlocks | Standard API | Support today |
|---|---|---|---|
| `internet` | Reach websites: any method, request bodies, WebSockets; remote images, media, fonts and styles. Only the sites in `origins` if listed (§7.3); WebRTC only without a list. | `fetch`, `XMLHttpRequest`, `WebSocket`, `<img>`, CSS | Desktop, Android, iOS |
| `camera` | Camera | `navigator.mediaDevices.getUserMedia({video})` | Desktop, Android, iOS |
| `microphone` | Microphone | `getUserMedia({audio})` | Desktop, Android; iOS untested |
| `geolocation` | Device location (the OS's own location service) | `navigator.geolocation.getCurrentPosition` / `watchPosition` | macOS, Windows, Android, iOS; Linux none |
| `fullscreen` | Element fullscreen. **On by default**; set `false` to forbid. | Fullscreen API | All (phones are always full screen) |
| `nearby` | Talk to pwebs on nearby devices over Bluetooth — copies of this one, or any pweb using the same service name | `navigator.portableweb.nearby` (§10) | macOS, Windows, Android, iOS |
| `clipboard_read` | Read what the user copied (a Paste button). Not needed for keyboard paste. iOS may also show its own "Allow Paste". | `navigator.clipboard.readText()` / `read()` (text) | Desktop, Android, iOS |
| `notifications` | System notifications **while the bundle is open** (it never runs after it's closed). The phone or Mac may also ask once for the viewer itself. Shown with the pweb's name and icon (or your `icon`, a bundle file or `data:` PNG/JPEG). | `Notification.requestPermission()`, `new Notification()` | Desktop, Android, iOS |
| `peers` | Reserved | — | Not implemented: denied |

**No permission needed** (don't declare): copying to the clipboard
(`clipboard_write` is accepted and ignored), the screen wake lock, speech
synthesis, the Fullscreen API (on by default).

**Deprecated, still read:** `"internet.read"`, `"internet.write"`, a nested
`"internet": { "read": …, "write": … }`, and the 0.1 `"network": true`.
Viewers merge them into one `internet` permission (any site if any of them
has no list, otherwise all their sites together). Write `internet`. There is
no read-only internet: a request that reads can carry data out in its
address, so the real limit is *which sites*.

### 7.3 Site lists (`origins`) — strongly recommended for internet access

```json
"internet": {
  "justification": "Signs you in and loads and saves your issues",
  "origins": ["github.com", "api.github.com", "https://*.githubusercontent.com"]
}
```

- **The user sees the list** ("Access the internet — only api.github.com,
  …"), and nothing else can be reached: not by `fetch`, not by images, not
  by WebRTC (removed with a list), not by the web engine on its own.
- Entries: `host` (implies `https://`), `https://host`, `https://*.example.com`
  (any subdomain, not the apex), `http://localhost:8080` (explicit port).
  No paths, no queries, no bare `*`. Leave `origins` out to mean "any site".
  Bad entries fail closed.
- **Sites in an explicit list are CORS-allowed** for this bundle, like a
  native app. This makes APIs that send no CORS headers usable (e.g.
  GitHub's OAuth device flow). "Any site" grants keep normal browser CORS.
- Changing the list makes the viewer ask the user again.
- Blocked requests reject like a network error and are logged as
  `[pweb] blocked …`. List **every** host you touch, including image and
  avatar CDNs.

### 7.4 Writing code for denial

```js
try {
  const stream = await navigator.mediaDevices.getUserMedia({ video: true });
} catch (err) {
  // NotAllowedError when not granted — offer <input type="file" accept="image/*" capture>
}

const nearby = navigator.portableweb?.nearby;   // undefined when not granted or not supported
if (!nearby) showSinglePlayerMode();
```

**Not supported vs. not allowed.** `navigator.portableweb.viewer` says
what *this viewer on this device* can provide, so you can tell "this
device can't" from "the user said no":

```js
const v = navigator.portableweb?.viewer;
// { name: "PortableWeb", version: "1.0.0", platform: "macos",
//   formats: ["0.1", "0.2"], capabilities: ["camera", "clipboard_read", …] }
if (v && !v.capabilities.includes("nearby")) {
  say("Playing together needs Bluetooth, which this viewer doesn't offer here.");
}
```

It never says what the user allowed or refused: a refused capability
still fails like any web denial. `platform` is one of `macos`, `windows`,
`linux`, `android`, `ios`, `ipados`. `navigator.portableweb` itself may be
missing in other viewers, so always use `?.`.

**Cameras: list them and let the user pick.** A computer often has more
than one camera (built-in, external, a phone used as a camera, virtual
cameras from video apps), and the default one may give no picture at all.
A camera pweb must not rely on the default:

1. Ask for any camera first (`getUserMedia({ video: true })`); device
   names are hidden until access is allowed.
2. Then list them with `navigator.mediaDevices.enumerateDevices()`
   (`kind === "videoinput"`), show a picker, and open the chosen one with
   `{ video: { deviceId: { exact: id } } }`. On phones, offer front/back
   with `facingMode` as well.
3. If no frames arrive within a couple of seconds (`video.videoWidth` is
   still 0), say so and try the next camera.
4. Remember the choice (a `storage.retained` key such as `ui.cameraId`)
   and fall back to the picker when that camera is gone.
5. Stop the tracks (`track.stop()`) when the camera screen closes or the
   page is hidden.

```js
async function openCamera(video, preferredId) {
  let stream = await navigator.mediaDevices.getUserMedia({ video: true });   // asks once
  const cams = (await navigator.mediaDevices.enumerateDevices()).filter(d => d.kind === "videoinput");
  const order = [preferredId, ...cams.map(c => c.deviceId)].filter(Boolean);
  for (const id of [...new Set(order)]) {
    stream.getTracks().forEach(t => t.stop());
    try { stream = await navigator.mediaDevices.getUserMedia({ video: { deviceId: { exact: id } } }); }
    catch { continue; }
    video.srcObject = stream; await video.play().catch(() => {});
    await new Promise(r => setTimeout(r, 2000));
    if (video.videoWidth > 0) return { stream, id, cams };   // got a picture
  }
  throw new Error("No camera gave a picture");
}
```

**Always show a visible message** when a capability or request fails
("Location is off for this file — you can type a place instead"). The
viewer asks only once, when the file opens. After a "Don't allow", nothing
else tells the user why a feature isn't working.

### 7.5 Sign-in to a web service (accounts and tokens)

Most pwebs need no account: their data is on the device or in the file.
Sign-in matters only when the pweb works with the user's account on a web
service (their GitHub issues, their calendar). A pweb has no server of its
own, and anyone can unzip the file and read its code, so it signs in like
an app on a TV or a command-line tool does.

**What works**

| Method | How | When |
|---|---|---|
| **OAuth device flow** (RFC 8628) — recommended | The pweb asks the service for a short code, shows it, and offers a link to the service's "enter code" page. The user opens it in their own browser (the viewer asks "Open in your browser?"), signs in there and types the code. Meanwhile the pweb polls the token endpoint until it gets a token. | Any service that supports it: GitHub, Microsoft, Google (for its "TV and limited input" scopes), and others. No redirect, no client secret. |
| **A token the user pastes** | A personal access token or API key the user creates on the service's website and pastes into the pweb. | Services without the device flow, and developer tools. Say exactly which permissions (scopes) to give it. |

**What doesn't work**

- **Redirect-based OAuth** (authorization code, with or without PKCE): the
  service has to send the user back to a web address, and a pweb has none
  it can receive on. Its origin is the viewer's private scheme, links open
  in the user's browser, and the bundle's window never navigates away.
- **"Sign in with …" buttons and SDKs** loaded from the provider: remote
  scripts and frames are never allowed (§6).
- **The user's browser session**: cookies and sign-ins in their browser are
  not shared with the pweb.
- **Client secrets in the code**: anyone with the file can read them. Use
  a public client (the device flow needs none).

**Declare the sites, and keep the token on the device**

- List **every** host the sign-in touches in `internet.origins` (the
  login host and the API host). Listed sites are CORS-allowed for the
  bundle, which is what makes token endpoints that send no CORS headers
  usable (§7.3).
- Keep the token in a `localStorage` key that is **not** listed in
  `storage.document` or `storage.retained`. Unlisted keys stay in the
  viewer on this device: never in the file, never in a copy the user
  sends, never in an export. Use a recognisable prefix (`auth.*`) and
  exclude it from any export you write yourself. Document data is **not**
  encrypted — it is meant to be readable by any viewer — so a token
  listed as document data would sit in the file in plain text.
- **Be ready to sign in again.** An update of the app, or the user's
  *Clear cache*, removes the token. A copy of the file on another device
  starts signed out, while its document data (if any) comes along.
- Offer **Sign out**: delete the key, and revoke the token if the service
  has an endpoint for it.
- Ask for the **smallest scope** that works, and say in the
  `justification` what the pweb does with the account.

```json
"permissions": {
  "internet": {
    "justification": "Signs you in to GitHub and reads and updates your issues",
    "origins": ["https://github.com", "https://api.github.com", "https://avatars.githubusercontent.com"]
  }
}
```

```js
// OAuth device flow (GitHub). CLIENT_ID is a public OAuth app's id, not a secret.
async function postForm(url, fields) {
  const r = await fetch(url, {
    method: "POST",
    headers: { Accept: "application/json", "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams(fields),
  });
  return r.json();
}

async function signIn(showCode) {
  const d = await postForm("https://github.com/login/device/code", { client_id: CLIENT_ID, scope: "repo" });
  showCode(d.user_code, d.verification_uri);            // e.g. "WDJB-MJHT" and a link the user opens
  let wait = (d.interval || 5) * 1000;
  const deadline = Date.now() + d.expires_in * 1000;
  while (Date.now() < deadline) {
    await new Promise((r) => setTimeout(r, wait));
    const t = await postForm("https://github.com/login/oauth/access_token", {
      client_id: CLIENT_ID,
      device_code: d.device_code,
      grant_type: "urn:ietf:params:oauth:grant-type:device_code",
    });
    if (t.access_token) {
      localStorage.setItem("auth.token", t.access_token);  // unlisted: stays on this device
      return t.access_token;
    }
    if (t.error === "slow_down") wait += 5000;
    else if (t.error !== "authorization_pending") throw new Error(t.error_description || t.error);
  }
  throw new Error("The code expired. Try again.");
}

const signOut = () => localStorage.removeItem("auth.token");
```

The `github-issues` demo is a complete example: a document listing your
repositories travels in the file, while the sign-in never does.

---

## 8. Storage: in the viewer vs. inside the file

Bundles use plain `localStorage` and IndexedDB. **Where the data is kept
is decided by the manifest**:

| | Viewer storage (default) | Document storage (listed in the manifest) |
|---|---|---|
| Where | The viewer's private per-bundle store on this device | Inside the `.pweb` file (`userdata/store.json`, blobs under `userdata/blobs/`) |
| Travels when the file is copied or shared | No | **Yes** |
| Use for | Settings, high scores, progress, sign-in tokens, caches, UI state | The user's *content*: notes, entries, drawings, photos, documents |
| Declared by | Nothing (everything unlisted) | `storage.document.localStorage` / `storage.document.indexedDB` |

```json
"storage": {
  "document": {
    "localStorage": ["todos", "doc.*"],
    "indexedDB": ["journal/entries", "media/*"]
  }
}
```

- **localStorage patterns**: an exact key (`"todos"`), or a prefix ending in
  `*` (`"doc.*"` matches `doc.1`, `doc.title`). `*` anywhere else is a
  literal character. A bare `"*"` is **rejected**; list your keys
  deliberately.
- **IndexedDB patterns**: `"database/objectStore"`, or `"database/*"` for
  every store in that database. The database name must be literal (no
  wildcards). Records can hold Dates, Blobs, ArrayBuffers, typed arrays,
  Maps and Sets. Each Blob is saved as its own file entry, so photos and
  voice notes really live in the file.
- **Anything not listed stays in the viewer and never enters the file.**
  This fails safe: a forgotten key can't leak into a file the user shares.
  **Never list tokens, passwords, API keys or caches** as document data.
- `"storage": "none"` means persist nothing (a kiosk, a demo, a report).
  `localStorage` then throws a `SecurityError` when touched and `indexedDB`
  is `undefined`, so don't call them (or check first). Keep state while the
  pweb is open in **JavaScript variables**; use **`sessionStorage`** for
  state that must survive a reload or a move to another page of your pweb —
  it is cleared when the window closes, so nothing is kept between runs.
  Both can be lost on phones if the system stops the viewer in the
  background. If anything must still be there next time, declare storage
  instead of `"none"`.
- **Retained** (`storage.retained.localStorage`, same patterns):
  viewer-storage keys that **survive an app update**. Every other viewer
  key is cleared when the app is updated (§8.1). Retained keys still stay
  in the viewer like everything else unlisted: never in the file, never
  shared. List **any non-sensitive data the user would miss after an
  update**:
  - settings: theme, text size, layout, the player's name;
  - progress: levels reached, high scores, streaks, tutorial seen;
  - non-sensitive caches worth keeping: downloaded public data, map
    tiles, computed results that are slow to rebuild.

  **Never list anything sensitive:** sign-in tokens, session data,
  passwords, API keys, or data fetched with the user's credentials
  (their private messages, account details). An update might come from
  someone else claiming to be your app, and it can read every retained
  key — that's why only both versions' lists are kept, and why the
  default is to clear.

  ```json
  "storage": {
    "document": { "localStorage": ["doc.*"] },
    "retained": { "localStorage": ["ui.*", "progress.*", "cache.tiles.*"] }
  }
  ```

  Only `localStorage` keys are kept for now; retained IndexedDB stores are
  read but still cleared on update. Keep large retained caches modest
  (localStorage is small), and expect the user may clear them.
- The viewer saves document data back into the file for you. Your app
  files never change; only `userdata/` does. If the file is read-only
  (e.g. some share targets), changes are kept in the viewer for that
  session.
- On load, listed keys and stores already hold the file's data **before
  your code runs** (`indexedDB.open` resolves after they are restored).
  Read them synchronously at startup as usual.
- Viewers let the user share or export the file with or without their
  data. You don't build that. To
  move *viewer* data between versions or devices, add your own export
  (download a JSON file) and import (`<input type="file">`).

### 8.1 What an update keeps, and what may be lost

A viewer may keep more than one copy of your pweb, and may offer the user
a newer version of it as an **update** (same `id`, higher `version`;
never a downgrade). What you can rely on:

- **An update keeps the user's content** — the document data in the file.
- **An update clears the rest of viewer storage** — sign-ins, tokens,
  caches, progress — **except keys that both the old and the new version
  list in `storage.retained`**. Someone can send a file that only
  *claims* to be your app; that's why only keys both versions declare are
  kept, and why the default is to clear. Anything the new version
  declares that the old one didn't is asked again.
- **Separate copies share nothing.** Two copies of your app that the user
  keeps separately (a "Japan trip" and an "Italy trip" journal) have their
  own viewer storage and permission answers; a fresh copy starts empty
  (not signed in).
- **A run may keep nothing.** A viewer may run a pweb without keeping it:
  viewer storage starts empty and may not be kept. The pweb isn't told.

**What this means for you:**

1. Put everything the user would hate to lose in **document storage**
   (§8). It survives copies, sharing and app updates.
2. List non-sensitive data the user would miss — settings, progress,
   worthwhile caches — in **`storage.retained`** so an update keeps it.
   Keep the same keys from version to version.
3. Treat **everything else in viewer storage as gone after an update**:
   sign-ins, tokens, session data, unlisted caches. Start sensibly when
   it's empty (sign in again, rebuild caches).
4. Retained data stays on this device. If progress should travel with the
   file (to another device, or when shared), make it document data
   instead, or add your own export / import (§8.2).
5. Keep `id` unique and stable, and bump `version` for every release
   (§11.2): that's how viewers recognise an update. A different `id` is a different
   app.

**Per-document state must be document data.** Anything that belongs to
one document (drafts, per-trip settings, the current page of a book) must
be a listed document key — it travels with the file when the user shares
it; viewer storage doesn't.

### 8.2 Versioning your data and moving it between versions

Your app's code changes; the user's data must keep working.

- **Version the stored data.** Keep a `schemaVersion` inside your document
  data, and migrate old shapes when the app loads. The viewer passes
  `userdata/` through unchanged, so the new code must be able to read what
  the old code wrote. Never rename a document key or IndexedDB store
  without migrating it.
- **Offer export and import** for viewer data the user cares about
  (progress, high scores) when it must move between devices. An app
  update keeps only `storage.retained` keys (§8.1). Downloads and the file picker are how data moves:

```js
// Export: everything this app keeps, as a JSON file the user saves.
function exportData() {
  const data = { app: "org.example.my-app", schemaVersion: 2, saved: {} };
  for (let i = 0; i < localStorage.length; i++) {
    const k = localStorage.key(i);
    if (!k.startsWith("auth.")) data.saved[k] = localStorage.getItem(k);   // never export tokens
  }
  const url = URL.createObjectURL(new Blob([JSON.stringify(data, null, 2)], { type: "application/json" }));
  const a = Object.assign(document.createElement("a"), { href: url, download: "my-app-data.json" });
  a.click();
  URL.revokeObjectURL(url);
}

// Import: <input type="file" accept="application/json" id="import">
document.getElementById("import").addEventListener("change", async (e) => {
  const file = e.target.files[0];
  if (!file) return;
  const data = JSON.parse(await file.text());
  if (data.app !== "org.example.my-app") return alert("That file isn't from this app.");
  const migrated = migrate(data);                       // your own schemaVersion upgrades
  for (const [k, v] of Object.entries(migrated.saved)) localStorage.setItem(k, v);
  location.reload();
});

function migrate(data) {
  if (data.schemaVersion === 1) { /* … reshape … */ data.schemaVersion = 2; }
  return data;
}
```

**Design tip:** decide early which keys are "the document". Prefix them
(`entry.*`, `doc.*`), keep everything else under another prefix (`ui.*`,
`auth.*`), and list only the document prefixes.

**Example: one app, two documents.** Two copies of `trip-journal.pweb`,
“Japan trip” and “Italy trip”, each carry their own entries (document
data) and have their own viewer storage; sharing “Japan trip” sends its
entries, never its settings or sign-ins.

---

## 9. Phones (Android, iOS)

- One bundle is on screen at a time, always **full screen**. Design
  mobile-first: `<meta name="viewport" content="width=device-width,
  initial-scale=1, viewport-fit=cover">`, respect
  `env(safe-area-inset-*)`, and make tap targets at least 44 px.
- **Double-tap zoom is off by default.** The viewer sets
  `touch-action: manipulation` on `html` as a low-priority default, so a
  quick second tap on a button (a counter, a game) doesn't zoom the page on
  iPhone and iPad; pinch-zoom still works. Any rule of yours wins: to bring
  double-tap zoom back, write `html { touch-action: auto; }`. Don't use
  `user-scalable=no` or `maximum-scale=1` in the viewport tag to stop
  zooming — they also take pinch-zoom away from people who need it. For
  a canvas game that handles its own gestures, set `touch-action: none` on
  the canvas.
- **A full-screen game: put `touch-action: none` on the whole game screen,
  not just the canvas.** If buttons over the canvas still allow pinch-zoom,
  a pinch that starts on one zooms the page, and the person can't pinch
  back out because the canvas takes every touch — they're stuck zoomed
  in. Keep menus and text screens zoomable, and
  scrollable: a landscape phone is only about 360 px tall, so don't put
  `overflow: hidden` on `html`/`body` for every screen — only on the game
  screen.
- **No system long-press menu by default.** The viewer also sets
  `-webkit-touch-callout: none` on `html` (same low priority), so a long
  press on an image or link doesn't bring up iPhone's "Save Image / Copy /
  Open" menu or a link preview — a pweb feels like an app. Text selection
  and Copy still work. To bring the menu back (a photo album where people
  save pictures), write e.g. `img { -webkit-touch-callout: default; }`.
  Link previews stay off: links leave a pweb only through the viewer's
  "Open this link in your browser?" question (§6).
- **The camera cutout and home bar** follow the web standard, the same on
  iPhone and Android:
  - **With `viewport-fit=cover`** the page fills the whole screen, under
    the camera too. `env(safe-area-inset-top)` (and `-bottom`, `-left`,
    `-right` in landscape) say how much is covered: pad your content by
    them, and let only the background reach the edges.

    ```css
    body { padding: env(safe-area-inset-top) env(safe-area-inset-right)
                    env(safe-area-inset-bottom) env(safe-area-inset-left); }
    ```
  - **Without it** your content stays clear of the cutout, and the strip
    beside it shows **your page's background colour** (`html`'s, else
    `body`'s; white if neither has one). Set a background colour even if
    you use a gradient or image, so the strip matches.
- When the user leaves the bundle, the viewer **pauses `<audio>/<video>`
  and suspends AudioContexts**, and resumes them on return. Also listen for
  `visibilitychange` and pause your own timers and game loops.
- Network behaviour on phones matches desktop: same permissions and site
  lists. Response streaming may arrive in one piece.
- iOS: a file opened in place from the Files app saves back to itself. A
  file received by AirDrop or Mail is the app's own copy; edits stay in it,
  and the user re-shares it.
- `navigator.vibrate()` works on Android (not on iOS). Treat it as optional.
- **The Back button (Android, and the back gesture)** first goes back in the
  bundle's own history; with no history left it returns to the Library
  with the bundle **still open**. So:
  - If you use `history.pushState` for screens (menu → game → results),
    Back walks those screens. Make each step back land somewhere sensible
    and never trap the user: don't push extra entries to block Back, and
    don't answer `popstate` with a question.
  - If leaving a screen needs confirming (ending a multiplayer game), show
    your own in-page dialog (§6), not `confirm()`; and offer a way to
    carry on.
  - Leaving to the Library is not quitting: nothing is lost, so it needs no
    "Are you sure?". Pause on `visibilitychange` instead.
- **In the background**: a bundle whose viewer is minimized may be
  paused, and then sends nothing. **iPhone/iPad** suspend the viewer a few
  seconds after it leaves the screen: timers stop, and a notification your
  code would create then appears only when the user comes back. Android
  and desktop usually keep a minimized bundle running for a while, so its
  notifications arrive, until the system stops it. Don't promise "we'll
  notify you" for anything that must arrive while the user is elsewhere;
  say "keep this open" instead, and on return check what's due (compare
  saved times with `Date.now()`) rather than trusting that a timer fired.
- **Orientation**: `"viewport": { "orientation": "landscape" }` (or
  `"portrait"`) holds the screen that way while the bundle is shown, for
  games that only work one way. iPads that allow split screen may ignore
  it. `screen.orientation.lock()` isn't available; use the manifest hint.

---

## 10. Nearby devices: `navigator.portableweb.nearby`

Lets pwebs on nearby devices exchange messages offline, over Bluetooth
(no Wi-Fi or internet needed). The two
sides can be **copies of one pweb** (a game) or **different pwebs** (a
remote and a display, a quiz master and player handsets). Phones and
computers can mix (Android, iPhone, Mac, Windows). Declare it:

```json
"permissions": { "nearby": { "justification": "Find the host's phone and play together" } }
```

### 10.1 Model

- **Star topology, host-based.** One device `host()`s; others
  `discover()` and `connect()`. Messages go only between a joiner and the
  host. **Joiners can't talk to each other directly**; the host relays at
  application level. Make the host the referee and the single source of
  truth.
- **Services: who finds whom.** A host offers a **service**; joiners look
  for one. Any pweb that names the same service finds it. The default is
  your own pweb `id`, so copies of your pweb find each other without
  saying anything. For two different pwebs, pick a reverse-domain name you
  own and use it on both sides (`"com.acme.shopdisplay"`); another pweb can
  also join your default service by naming your `id`. A service isn't a
  secret or a lock: anyone can name it.
- **Who is on the other side.** Before anything else flows, each side
  learns the other's pweb — its manifest `id`, `version` and `title`:
  `e.peer.app` on the host's `peerrequest` (before you accept) and
  `conn.hostApp` on the joiner. **Decide for yourself**: accept only the
  pwebs and versions you understand, and turn the rest away with a
  message ("Update Photo Remote to 2.x"). These details are what the other
  side *declares* — right for "do we speak the same version", **not proof**
  of who made it. The pairing code is what keeps strangers out. Also send
  your own message-format version in your first message, and check it.
- **Pairing:** when someone connects, both screens show the same
  **6-digit code** (`conn.code` on the joiner, `peerrequest.code` on the
  host). The host's page **must show the code prominently** next to
  Accept/Reject and ask the person to check it matches the other screen —
  that comparison is the only protection against someone in the middle,
  and in a pweb it is your page that draws it. Nothing else flows until
  the host accepts. Everything after that is encrypted end to end.
- **Limits:**
  - up to **7 peers** per host;
  - messages must be **JSON-compatible** values, **≤ 60 KB** after
    serialisation;
  - **≤ 50 messages per second** per link (extra messages are dropped);
  - the advertised name is cut to 20 bytes of UTF-8;
  - discovery takes 0.5–15 s (default 3 s);
  - an unanswered request times out after 60 s.
- Bluetooth is slowish: think **tens of milliseconds** per message and
  tens of KB per second. Fine for turns, taps and game state; wrong for
  big photos, streaming or real-time physics. A photo for a remote: scale
  it to about 480 px and JPEG quality 0.6 so it fits one message.

### 10.2 API

```ts
navigator.portableweb.nearby: {
  host(options?: { name?: string; maxPeers?: number; service?: string; remember?: boolean; acceptKnown?: boolean }): Promise<NearbySession>;
  discover(options?: { timeoutMs?: number; service?: string }): Promise<Array<{ id: string; name: string; paired: boolean }>>;
  connect(hostId: string, options?: { name?: string; remember?: boolean }): Promise<NearbyConnection>;
  paired(): Promise<Array<{ id: string; name: string; app?: { id: string; title: string }; added: string; lastSeen: string }>>;
  forget(id: string): Promise<void>;
}

type Peer = { id: string; name: string; app?: { id: string; version: string; title: string }; paired?: boolean };

interface NearbySession extends EventTarget {         // the host
  readonly maxPeers: number;
  readonly peers: Peer[];
  send(peerId: string, data: any): Promise<void>;      // to one joiner
  broadcast(data: any): Promise<void>;                 // to every joiner
  close(): Promise<void>;
  // events:
  //  "peerrequest"      { peer: Peer, code: string, accept(): Promise, reject(): Promise }
  //  "peerconnected"    { peer }
  //  "peerdisconnected" { peer }
  //  "message"          { peerId, data }
  //  "close"            { reason }
}

interface NearbyConnection extends EventTarget {      // a joiner
  readonly code: string;          // show it so the host can compare
  readonly hostName: string;
  readonly hostApp: { id: string; version: string; title: string } | null;   // the host's pweb
  readonly paired: boolean;           // remembered pairing: the host proved it's the one you paired with
  readonly accepted: Promise<void>;   // resolves on accept; rejects if turned down or the link ends
  send(data: any): Promise<void>;     // to the host
  close(): Promise<void>;
  // events: "accepted", "rejected", "message" { data }, "close" { reason }
}
```

**`maxPeers` defaults to 1.** Pass `maxPeers: 7` for group games.
`service` (1–128 letters, digits, `.`, `_`, `-`): the meeting point.
Default: your pweb `id`. Use a reverse-domain name you own so unrelated
pwebs don't share yours by accident (`"com.acme.quiz.lobby"`, not
`"lobby"`). One host per service per device.

**Remembered pairing** (`remember: true` on both sides). After one
connection confirmed with the code, the two devices remember each other.
Next time each proves the key it was paired with: `peer.paired` (host) and
`conn.paired` (joiner) are `true`, and you don't need to show the code. A
host with `acceptKnown: true` lets a paired device straight in — it gets
`peerconnected` (with `peer.paired`) and no `peerrequest`. `discover()`
marks hosts *named* like a paired one (`paired`) — a hint; the proof comes
on `connect()`. List them with `nearby.paired()` and offer **Forget**
(`nearby.forget(id)`). The viewer keeps this for the copy of your pweb on
that device, never in the file: a copy someone receives isn't paired.
Without `remember` nothing is stored. Links still drop (out of range,
sleep): reconnect yourself — with pairing it's silent.

**Use `remember` only when the user asks for it or the use case needs
it.** The default is no `remember`: every connection is confirmed with
the code, and nothing about the other device is kept. Turn it on when:

- the user asks for it ("pair once", "connect by itself next time"); or
- the pwebs are made to stay paired with one device over many sessions:
  a **dashboard or display and its remote**, a scoreboard and its
  controller, a presenter's screen and clicker, a kiosk and its admin
  phone.

Don't use it for games with whoever is in the room, one-off sharing,
quizzes or anything where the people change. A remembered device is let
in again without anyone checking a code (with `acceptKnown`, without
anyone being asked at all), so it should only be one the user means to
trust from now on. When you do use it, offer **Forget** in the pweb and
tell the user it stays paired (§2.3): *"The remote pairs once; after that
it connects by itself. Forget it in Settings."*

Your own `id`, `version` and `title` are in `navigator.portableweb.app` —
read your version from there instead of repeating it in your code.

### 10.3 Recommended pattern

```js
const nearby = navigator.portableweb?.nearby;

// Host
const session = await nearby.host({ name: playerName, maxPeers: 7 });
session.addEventListener("peerrequest", (e) => {
  if (e.peer.app && e.peer.app.id !== navigator.portableweb.app.id) return e.reject();  // only copies of this pweb
  showJoinRequest(e.peer.name, e.code, () => e.accept(), () => e.reject());
});
session.addEventListener("peerconnected", (e) => { addPlayer(e.peer); session.send(e.peer.id, { type: "welcome", state: fullState() }); });
session.addEventListener("peerdisconnected", (e) => removePlayer(e.peer.id));
session.addEventListener("message", (e) => handleMove(e.peerId, e.data));   // validate everything: you are the referee

// Joiner
const hosts = await nearby.discover({ timeoutMs: 4000 });       // show a list, let the user pick
const conn = await nearby.connect(hosts[0].id, { name: playerName });
showCode(conn.code);                                            // "Show this code to the host"
conn.addEventListener("message", (e) => applyState(e.data));
conn.addEventListener("close", () => backToStart("The host ended the game"));
await conn.accepted;                                            // throws if rejected
conn.send({ type: "hello" });
```

Tips:

- Give every message a `type`. Have the host send **full state or
  snapshots** (not only deltas), so a late joiner or a dropped message
  resyncs itself. Let a joiner send `{type:"hello"}` to ask for a resync.
- Keep per-player secrets (cards, tickets) on the host and send each one
  only to its owner with `send(peerId, …)`. Use `broadcast` for public
  state.
- Names can repeat at a family table. Identify players by `peerId` on the
  host, and send a private "you won" rather than comparing names.
- Always offer a **one-device fallback** (pass-and-play, solo or caller
  mode) for when `nearby` is undefined.
- Ask for the player's name before hosting or joining, and remember it in
  an unlisted `localStorage` key.
- **Two different pwebs** (a remote and a display): both name the same
  service, the host accepts only the joiner pweb it knows
  (`e.peer.app.id === "com.acme.remote"`, a version it understands), and
  the remote checks `conn.hostApp` the same way. Keep media (photos,
  songs) on the device that shows it — add it there with a file input —
  and send only commands over Nearby. This is a case for `remember: true`
  (and `acceptKnown` on the display): the remote pairs once and then connects by itself; retry
  `discover` + `connect` every few seconds after `close` to reconnect.
  Keep messages under 50 a second (a pointer: ~15 a second).
- **Testing without Bluetooth:** in a normal browser, define a fake
  `navigator.portableweb.nearby` over `BroadcastChannel` and open several
  tabs. Appendix C has one.

---

## 11. Editing and updating an existing bundle

People usually change a `.pweb` by giving it back to an AI with new
instructions. A careless regeneration looks like the same document but
silently loses the user's data, or stops being recognised as an update.

### 11.1 Same app, or a new one

| The user asks… | `id` | `version` | `userdata/` (the user's saved data) |
|---|---|---|---|
| "Edit / fix / redesign / add to **this**" | **Keep it exactly.** | **Bump it** (§11.2). | **Keep it**, byte for byte, unless the user explicitly asked to reset — confirm first. |
| "Make something **new**, inspired by this" | **New** `id` (§5.4). | `1.0.0` | Leave it out (a fresh, empty document). |
| "Make a copy for my sister with my entries" | Nothing to build: the viewer's **Duplicate** or **Share ▸ with content** does that. Say so. | | |

When it's unclear, ask: *"Should this replace your current Trip Journal
(an update — your entries are kept), or be a separate new app?"*

### 11.2 Versions: recommend, tell, then do

Every changed file must have a **higher `version`** with the same `id`,
or the viewer won't offer it as an update (an equal or lower version is
added only as a separate copy; viewers never downgrade).

- **Patch** (`1.2.0 → 1.2.1`): fixes, wording, styling.
- **Minor** (`1.2.0 → 1.3.0`): new features, new screens; stored data
  keeps its shape.
- **Major** (`1.2.0 → 2.0.0`): stored data changes shape (renamed keys,
  restructured records) — migrate it (§8.2) — or the app changes
  substantially.

Tell the user the number and what updating means, in one or two lines:

> This is **Trip Journal 1.3.0** (adds a map view). When you open it, your
> viewer will offer it as an update to your copies — your entries are kept;
> theme and text size too. You'll be asked once about location, which the
> map needs.

If the app keeps sign-ins, or progress that isn't document data or
retained, add: *"Updating clears its data on this device: you'll sign in
again, and unsaved progress resets."*
If that's a problem for the user, move what matters into document storage
or `storage.retained` as appropriate (§8.1) before shipping.

**Date the version.** `created` is when *this version* was made, not when
the app was first made: set it to the current time (ISO 8601, UTC, e.g.
`"2026-11-28T13:40:00Z"`) every time you raise `version`. Viewers show it
with the version.

`pweb.py bump <folder> patch|minor|major` edits the version for you and
sets `created` to now.

### 11.3 Keep the data contract

- Keep the same document key names, the same `storage.document` and
  `storage.retained` patterns, and the same IndexedDB database and
  store names — or migrate them (§8.2). A retained key dropped from the
  new manifest is cleared on update.
- Add to `schemaVersion` when the data shape changes, and migrate on load.

### 11.4 Work from the files

- **Unpack, edit, repack with `userdata/`:** `pweb.py unpack old.pweb
  app/`, edit, `pweb.py pack app/ new.pweb --keep-userdata`. Don't rewrite
  the bundle from memory and lose files you didn't look at.
- **Don't read or edit `userdata/`** unless the user asks you to change
  their data. Treat it as opaque and carry it over.
- **Re-check the manifest after a UI rewrite.** AI edits often drop a site
  from an `origins` list or a permission the code still uses, and leave
  permissions it no longer uses. `pweb.py validate` flags code that uses a
  capability the manifest doesn't declare.
- **Treat the code as the truth.** Notes from an earlier session are a
  shortcut, never over what the HTML and JS actually do.

*Still open (not yet decided):* a standard "living summary" file that
travels in the bundle for the next editor, and whether structured
documents (albums, decks) should use a declared, viewer-readable data
format instead of app-private storage. Until they're defined, don't invent
a location or format for them.

---

## 12. Packing, unpacking, validating

**A. `pweb.py`** — one Python file, no dependencies
(<https://raw.githubusercontent.com/portableweb/spec/main/scripts/pweb.py>; also at <https://portableweb.org/tools/pweb.py>;
a short pack/unpack-only version is in Appendix B):

```sh
python3 pweb.py pack my-app/ my-app.pweb                  # new bundle (userdata/ left out)
python3 pweb.py pack my-app/ my-app.pweb --keep-userdata  # edited bundle: keep the user's data
python3 pweb.py unpack my-app.pweb my-app/                # for editing (keeps userdata/)
python3 pweb.py validate my-app.pweb                      # errors + warnings; exit 1 on errors
python3 pweb.py info my-app.pweb                          # id, version, app hash, permissions
python3 pweb.py hash my-app.pweb                          # app hash (same as the viewers')
python3 pweb.py bump my-app/ minor                        # 1.2.0 -> 1.3.0
```

`pack` validates first and refuses a bundle with errors; `validate` also
warns about remote scripts, `eval`, iframes, service workers, a missing
512 px icon, undeclared capabilities and risky storage patterns.

**Self-check** (Appendix E): when your sandbox can't download `pweb.py`,
paste and run it; it checks what most often goes wrong and agrees with
`pweb.py` on errors.

**B. Shell (`zip`)**, when nothing else is available:

```sh
cd my-app/                                  # the folder that holds manifest.json
printf 'application/vnd.portableweb+zip' > mimetype
rm -f ../my-app.pweb
zip -X -0 ../my-app.pweb mimetype           # first, stored, no extra fields
zip -X -r ../my-app.pweb . -x mimetype -x '.*' -x '*/.*' -x '__MACOSX/*'
```

(This keeps `userdata/` if it's in the folder.) Check: `unzip -l
my-app.pweb | head -5` lists `mimetype` first.

---

## 13. Checklist before you hand over a bundle

- [ ] It's **one `.pweb` file**, and `pweb.py validate` (or the Appendix E
      self-check) shows no errors; you told the user which one you ran and
      invited them to come back with anything that doesn't work.
- [ ] `mimetype` is first, stored, and exactly `application/vnd.portableweb+zip`.
- [ ] `manifest.json` has `spec_version`, a unique lowercase reverse-domain
      `id` (not `org.example.*`), a SemVer `version`, `title`, and an
      `entry` that exists.
- [ ] **No `http(s)://` script, stylesheet, font or iframe URLs**: every
      library and font is a local file. Search your output for `https://`.
- [ ] No `eval` or `new Function` (check minified libraries too), no
      iframes, no form submission, no service worker.
- [ ] All paths are relative and their case matches the files.
- [ ] Every capability used is declared, with a justification. Internet
      access has an `origins` list naming **every** host. Nothing unused
      is declared.
- [ ] Each permission has a working fallback when denied, and every
      failure shows the user a message.
- [ ] The user's content is listed under `storage.document`; non-sensitive
      settings, progress and worthwhile caches under `storage.retained`;
      tokens and session data in neither. No client secrets or tokens in
      the code; sign-in uses the device flow or a pasted token (§7.5).
- [ ] The app starts cleanly with **empty viewer storage** (after an update
      everything but retained keys is gone, §8.1).
- [ ] A 512×512 PNG icon is in `icons`: full-bleed and opaque to the
      edges, no rounded corners, frame or margins, symbol in the middle,
      `"purpose": "any maskable"` (§5.5).
- [ ] Works at phone width (≥ 340 px) and with touch; pauses on
      `visibilitychange`. No `user-scalable=no` / `maximum-scale=1`. `min_width` left out unless truly needed.
- [ ] No `alert` / `confirm` / `prompt` and no `beforeunload` warning:
      questions are in-page `<dialog>`s; Back never traps the user (§9).
- [ ] Nearby games: host is the referee, `maxPeers` is set, the join code
      is shown on both sides, resync on join, a fallback without
      Bluetooth exists.
- [ ] `remember` (remembered pairing) only if the user asked for it or the
      pwebs stay paired by design (a display and its remote), with a
      **Forget** control; otherwise left out (§10.2).
- [ ] Nothing of yours under `userdata/`; your own manifest fields under
      your reverse-domain key.
- [ ] Editing an existing bundle: same `id`, `version` bumped,
      `userdata/` carried over, data migrated if its shape changed, and
      the user told the new version and what updating clears (§11).
- [ ] You told the user: what it does, the `id` (new bundles), what it
      asks permission for, and where their data is saved (§2.3).

---

## Appendix A — a complete minimal bundle

`manifest.json`

```json
{
  "spec_version": "0.2",
  "id": "org.example.counter",
  "version": "1.0.0",
  "title": "Counter",
  "description": "Counts things. The count is saved inside this file.",
  "entry": "index.html",
  "icons": [{ "src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable" }],
  "viewport": { "preferred_width": 360, "preferred_height": 480, "min_width": 300, "min_height": 360 },
  "storage": { "document": { "localStorage": ["count"] } }
}
```

`index.html`

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>Counter</title>
  <style>
    body { font: 600 20px system-ui, sans-serif; display: grid; place-items: center; height: 100vh; margin: 0; }
    button { font: inherit; font-size: 64px; width: 200px; height: 200px; border-radius: 50%; }
  </style>
</head>
<body>
  <button id="b"></button>
  <script>
    const b = document.getElementById("b");
    let n = Number(localStorage.getItem("count") || 0);   // restored from the file before this runs
    const show = () => (b.textContent = n);
    b.onclick = () => { n++; localStorage.setItem("count", String(n)); show(); };
    show();
  </script>
</body>
</html>
```

Add a 512×512 `icon-512.png` (full-bleed, §5.5), then pack (§12).

## Appendix B — minimal pack / unpack in Python

The full tool (`pack`, `unpack`, `validate`, `info`, `hash`, `bump`) is
<https://raw.githubusercontent.com/portableweb/spec/main/scripts/pweb.py> (copy at <https://portableweb.org/tools/pweb.py>). Code sandboxes
that block most sites usually still allow GitHub. When you can't fetch it, this is
enough to produce a valid file:

```python
#!/usr/bin/env python3
"""pweb_min.py pack <folder> <out.pweb> [--keep-userdata] | unpack <file.pweb> <folder>"""
import os, re, sys, zipfile

MIME = b"application/vnd.portableweb+zip"
JUNK = {".DS_Store", "Thumbs.db", "desktop.ini", "__MACOSX", ".git"}
STORED = re.compile(r"\.(png|jpe?g|gif|webp|avif|mp4|webm|mp3|ogg|m4a|woff2?|zip|gz|br)$", re.I)
T = (1980, 1, 1, 0, 0, 0)

def safe(n):
    return n and not n.startswith("/") and "\\" not in n and not re.match(r"^[A-Za-z]:", n) \
        and all(p not in ("", ".", "..") for p in n.rstrip("/").split("/"))

def pack(src, out, keep):
    if not os.path.isfile(os.path.join(src, "manifest.json")): sys.exit("no manifest.json")
    files = []
    for root, dirs, names in os.walk(src):
        dirs[:] = sorted(d for d in dirs if d not in JUNK and not d.startswith("."))
        for n in sorted(names):
            if n in JUNK or n.startswith("."): continue
            rel = os.path.relpath(os.path.join(root, n), src).replace(os.sep, "/")
            if rel == "mimetype" or (rel.startswith("userdata/") and not keep): continue
            files.append(rel)
    with zipfile.ZipFile(out, "w") as z:
        i = zipfile.ZipInfo("mimetype", T); i.compress_type = zipfile.ZIP_STORED
        z.writestr(i, MIME)                                   # first, stored, no extra field
        for rel in files:
            i = zipfile.ZipInfo(rel, T); i.external_attr = 0o644 << 16
            i.compress_type = zipfile.ZIP_STORED if STORED.search(rel) else zipfile.ZIP_DEFLATED
            with open(os.path.join(src, rel), "rb") as f: z.writestr(i, f.read())
    print(f"packed {len(files) + 1} entries -> {out}")

def unpack(src, dest):
    with zipfile.ZipFile(src) as z:
        for i in z.infolist():
            if not safe(i.filename): sys.exit(f"unsafe path {i.filename!r}")
        for i in z.infolist():
            if i.filename != "mimetype" and not i.filename.endswith("/"):
                p = os.path.join(dest, i.filename); os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
                with open(p, "wb") as f: f.write(z.read(i))
    print(f"unpacked -> {dest}")

a = [x for x in sys.argv[1:] if x != "--keep-userdata"]
if len(a) == 3 and a[0] == "pack": pack(a[1], a[2], "--keep-userdata" in sys.argv)
elif len(a) == 3 and a[0] == "unpack": unpack(a[1], a[2])
else: sys.exit(__doc__)
```


## Appendix C — fake `nearby` for browser testing (not for shipping)

Load this before your app in a plain browser and open two or more tabs on
the same `http://localhost` page. Each tab acts as one device.

```js
(function () {
  const me = Math.random().toString(36).slice(2, 8), ch = new BroadcastChannel("fake-nearby");
  const adverts = new Map(), conns = new Map(); let session = null;
  const ev = (type, props) => Object.assign(new Event(type), props);
  ch.onmessage = ({ data: m }) => {
    if (m.t === "advert" && m.from !== me) adverts.set(m.from, m.name);
    if (m.t === "probe" && session) ch.postMessage({ t: "advert", from: me, name: session.name });
    if (m.to !== me) return;
    if (m.t === "join" && session) {
      const code = String(1000 + Math.floor(Math.random() * 9000));
      ch.postMessage({ t: "code", to: m.from, from: me, code });
      session.dispatchEvent(ev("peerrequest", { peer: { id: m.from, name: m.name }, code,
        accept: async () => { session.peers.push({ id: m.from, name: m.name }); ch.postMessage({ t: "ok", to: m.from, from: me });
                              session.dispatchEvent(ev("peerconnected", { peer: { id: m.from, name: m.name } })); },
        reject: async () => ch.postMessage({ t: "no", to: m.from, from: me }) }));
    }
    if (m.t === "msg" && session) session.dispatchEvent(ev("message", { peerId: m.from, data: m.data }));
    const c = conns.get(m.from);
    if (c) {
      if (m.t === "code") c._code(m.code); if (m.t === "ok") c._ok(); if (m.t === "no") c._no(new Error("rejected"));
      if (m.t === "msg") c.dispatchEvent(ev("message", { data: m.data }));
      if (m.t === "bye") c.dispatchEvent(ev("close", { reason: "closed" }));
    }
    if (m.t === "bye" && session) { session.peers = session.peers.filter((p) => p.id !== m.from);
      session.dispatchEvent(ev("peerdisconnected", { peer: { id: m.from } })); }
  };
  const nearby = {
    async host({ name = "Host", maxPeers = 1 } = {}) {
      session = Object.assign(new EventTarget(), { name, maxPeers, peers: [],
        send: async (id, data) => ch.postMessage({ t: "msg", to: id, from: me, data: JSON.parse(JSON.stringify(data)) }),
        broadcast: async (data) => session.peers.forEach((p) => ch.postMessage({ t: "msg", to: p.id, from: me, data })),
        close: async () => { session.peers.forEach((p) => ch.postMessage({ t: "bye", to: p.id, from: me })); session = null; } });
      ch.postMessage({ t: "advert", from: me, name }); return session;
    },
    async discover({ timeoutMs = 3000 } = {}) {
      adverts.clear(); ch.postMessage({ t: "probe", from: me });
      await new Promise((r) => setTimeout(r, Math.min(timeoutMs, 400)));
      return [...adverts].map(([id, name]) => ({ id, name }));
    },
    async connect(hostId, { name = "Player" } = {}) {
      const c = new EventTarget(); let gotCode;
      c.accepted = new Promise((ok, no) => { c._ok = ok; c._no = no; }); c.accepted.catch(() => {});
      const codeP = new Promise((r) => (gotCode = r)); c._code = gotCode; c.hostName = adverts.get(hostId);
      c.send = async (data) => ch.postMessage({ t: "msg", to: hostId, from: me, data });
      c.close = async () => { ch.postMessage({ t: "bye", to: hostId, from: me }); conns.delete(hostId); };
      conns.set(hostId, c); ch.postMessage({ t: "join", to: hostId, from: me, name });
      c.code = await codeP; return c;
    },
  };
  Object.defineProperty(navigator, "portableweb", { value: { nearby } });
})();
```

---

## Appendix D — prompt snippet for AI tools

> When something you build would be useful to keep, use offline, or share
> (a game, a tool, a tracker, a journal, an explainer), offer it as a
> **PortableWeb file (`.pweb`)** and deliver **one packed file**. A
> `.pweb` is a ZIP: first entry an uncompressed `mimetype` containing
> `application/vnd.portableweb+zip`, then `manifest.json` (`spec_version`
> "0.2", a unique lowercase reverse-domain `id` — not `org.example` —,
> SemVer `version`, `title`, `entry`) and the app files, with a 512×512 PNG
> icon drawn full-bleed (background to every edge, no rounded corners,
> frame or margins; viewers round it) and declared `"purpose": "any maskable"`. Use only local files: no CDN scripts, fonts or iframes; no `eval`
> or `new Function`; no service worker; no `<form>` submission. Use
> standard web APIs. Declare each capability you use (`internet` with an
> `origins` list, `camera`, `microphone`, `geolocation`, `clipboard_read`,
> `notifications`, `nearby`) in
> `manifest.permissions` with a justification (use nearby `remember` only
> when the user asks or the pwebs stay paired by design, like a display
> and its remote), and handle denial with a
> visible message. For a camera, list the cameras after access is allowed
> and let the user pick; the default one may show nothing. Keep the user's content in `localStorage` keys or
> IndexedDB stores listed under `storage.document` (saved inside the
> file); list non-sensitive data the user would miss after an update
> (settings, progress, worthwhile caches) under `storage.retained`;
> never list tokens or session data in either. To sign in to a web service, use the OAuth device
> flow or a token the user pastes, never a client secret (§7.5). Design for phones and desktop. Ask at most two short
> questions, and only when the answer changes what you build. When
> **editing** a `.pweb`, keep its `id` and its `userdata/` folder, bump
> `version` (patch fixes, minor features, major data changes, migrating
> data), and tell the user the new version and that updating clears
> sign-ins and on-device data except retained keys. Validate with
> `pweb.py validate` (or, offline, the self-check from portableweb.org/authoring.md
> Appendix E) before handing it over, and tell the user the `id`, what it
> asks permission for, where their data is saved, and that they can come
> back with anything that doesn't work in the viewer.

---

## Appendix E — self-check without downloads

For sandboxes with no internet, where `pweb.py` can't be fetched. Save as
`selfcheck.py`, run `python3 selfcheck.py my-app.pweb`. Standard library
only. It checks the container (`mimetype` first, stored, exact text, no
extra field), the manifest (`spec_version` "0.2", `id`, `version`,
`title`, `entry`, icons, no bare `"*"` in storage) and the code (remote
scripts and stylesheets, iframes, `eval`, `alert`, capabilities used but
not declared). `pweb.py validate` checks more; the two agree on errors,
except that this one treats `spec_version` "0.1" as an error (write 0.2).

```python
import json, re, sys, zipfile
z = zipfile.ZipFile(sys.argv[1]); names = set(z.namelist()); err, warn = [], []
first = z.infolist()[0]
if first.filename != "mimetype": err.append("mimetype must be the first entry")
elif first.compress_type != zipfile.ZIP_STORED: err.append("mimetype must be stored, not compressed")
else:
    z.fp.seek(first.header_offset + 28)
    if int.from_bytes(z.fp.read(2), "little"): err.append("mimetype must have no extra field")
    if z.read("mimetype") != b"application/vnd.portableweb+zip": err.append("mimetype text must be exactly application/vnd.portableweb+zip")
try: m = json.loads(z.read("manifest.json"))
except Exception as e: sys.exit(f"error: manifest.json missing or not JSON ({e})")
if str(m.get("spec_version")) != "0.2": err.append('spec_version must be "0.2"')
mid = str(m.get("id", ""))
if not re.fullmatch(r"[a-z0-9]+(\.[a-z0-9-]+)+", mid): err.append("id must be lowercase reverse-domain")
elif re.match(r"(org|com|net)\.example\.", mid): warn.append("id uses example.*: use a domain the user controls or me.<name>.<app>")
if not re.fullmatch(r"\d+\.\d+\.\d+([-+][0-9A-Za-z.-]+)*", str(m.get("version", ""))): err.append("version must be SemVer, e.g. 1.0.0")
if not 1 <= len(str(m.get("title") or "")) <= 200: err.append("title must be 1-200 characters")
if m.get("entry") not in names: err.append("entry file is missing from the bundle")
if "created" not in m: warn.append('no "created" date (ISO 8601, when this version was made)')
icons = m.get("icons") or []
err += [f"icon {i.get('src')} is missing" for i in icons if i.get("src") not in names]
if not any("512" in str(i.get("sizes")) and str(i.get("src")).lower().endswith(".png") for i in icons): warn.append("no 512x512 PNG icon")
for sec in ("document", "retained"):
    for pats in ((m.get("storage") or {}) if isinstance(m.get("storage"), dict) else {}).get(sec, {}).values():
        if "*" in pats: err.append(f'storage.{sec}: a bare "*" is not allowed')
perms = m.get("permissions") or {}
warn += [f"permission {k} has no justification" for k, v in perms.items() if v is True or (isinstance(v, dict) and not v.get("justification"))]
uses = {"camera": r"getUserMedia\s*\(\s*\{[^}]*video", "microphone": r"getUserMedia\s*\(\s*\{[^}]*audio",
        "geolocation": r"navigator\.geolocation", "nearby": r"portableweb\??\.\s*nearby",
        "internet": r"\bfetch\s*\(\s*['\"`]https?://|new\s+WebSocket\s*\(\s*['\"`]wss?://|XMLHttpRequest",
        "notifications": r"\bNotification\b", "clipboard_read": r"clipboard\s*\.\s*read(Text)?\s*\("}
for n in sorted(names):
    if n.startswith("userdata/") or not re.search(r"\.(html?|m?js|css)$", n, re.I): continue
    t = z.read(n).decode("utf-8", "replace")
    if re.search(r"<script[^>]+src\s*=\s*['\"](https?:)?//", t, re.I): warn.append(f"{n}: remote script never loads; bundle it locally")
    if re.search(r"<link[^>]+href\s*=\s*['\"](https?:)?//", t, re.I): warn.append(f"{n}: remote stylesheet or font; bundle it locally")
    if re.search(r"<iframe\b", t, re.I): warn.append(f"{n}: <iframe> is not allowed")
    if re.search(r"\beval\s*\(|new\s+Function\s*\(", t): warn.append(f"{n}: eval / new Function is blocked")
    if re.search(r"(?:\bwindow\.|(?<![\w$.]))(?:alert|confirm|prompt)\s*\(", t): warn.append(f"{n}: use an in-page <dialog>, not alert/confirm/prompt")
    warn += [f"{n}: uses {p} but the manifest doesn't declare it" for p, rx in uses.items() if p not in perms and re.search(rx, t)]
for e in err: print("error:  ", e)
for w in dict.fromkeys(warn): print("warning:", w)
print("self-check:", "FAILED" if err else "ok", f"({len(err)} errors, {len(set(warn))} warnings) — the full check is pweb.py")
sys.exit(1 if err else 0)
```
