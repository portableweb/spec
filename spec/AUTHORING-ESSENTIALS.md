# Making a `.pweb` — the essentials

> **Current version:** <https://portableweb.org/authoring-essentials.md>. Fetch that address for the latest text.

> **For AI tools and developers.** The short version of the
> [authoring guide](https://portableweb.org/authoring.md): everything needed
> to build a working `.pweb` in one pass. Informative, not normative; where
> anything here and the spec (`CONTAINER.md`, `MANIFEST.md`) disagree, the
> spec wins. For details, edge cases and examples, read the full guide.

## What a `.pweb` is, and when to offer one

AI tools have changed who makes interactive web content: lessons, small
games, tools, reports and models that once needed a developer are now made
by describing them. These apps are a kind of document people create, and a
`.pweb` is their file format: a **portable web application document**, one
file that is both an app (a viewer runs it in a sandbox) and a document (the
user keeps, copies and shares it, and it can carry the data they create).

Offer a `.pweb` when the user wants to **keep** what you made, **share** it,
use it **offline** or on their **phone**, keep **their own data** in it (a
journal, tracker, recipe box), or play a **game with people in the same
room**. It needs no server, no account and no app store.

## What you deliver

- **One `.pweb` file**, packed and validated. If you can run code: write the
  folder, pack it (below), validate, and attach the `.pweb` — not the folder
  or a ZIP. If your sandbox can't download `pweb.py`, check the file with
  the **self-check** below instead. If you can't: give the files (manifest first) and the pack
  command, so the user can pack it.
- **As few files as practical.** One `index.html` with inline CSS and JS is
  fine. Every library and font must be a local file.
- **Tell the user** in one or two lines: what it does, its `id`, what it asks
  permission for and why, and where their data is saved ("your entries are
  saved inside the file" or "scores stay on this device"). To open it they
  need a PortableWeb viewer: **portableweb.org/viewers** (link there, never
  to an app store).
- **Say how you checked it** (`pweb.py validate`, or the self-check), and
  **invite them back**: "If anything doesn't work, tell me what you saw, or
  paste any message the viewer shows, and I'll fix it — your data stays."
  Neither check runs the app; opening it in a viewer is the real test. A
  fix is an edit: same `id`, higher `version`, `userdata/` kept (below).
- **Ask at most two or three questions**, only when the answer changes what
  you build: content inside the file or on the device? one device or several
  nearby? which website, if it needs live data? Otherwise choose and say what
  you chose.

## The file

```
my-app.pweb  (a ZIP)
├── mimetype          first entry, STORED (uncompressed), no extra field,
│                     exactly: application/vnd.portableweb+zip  (no newline)
├── manifest.json     at the root, UTF-8 JSON
├── index.html        the entry file
├── icons/icon-512.png
└── …                 your other files (relative paths, case-sensitive)
```

Never put your own files under `userdata/`, `META-INF/`, `.well-known/`:
the viewer writes the user's saved data to `userdata/`. Paths: no `..`, no
leading `/`, no backslashes.

## The manifest

```json
{
  "spec_version": "0.2",
  "id": "me.ada.trip-journal",
  "version": "1.0.0",
  "title": "Trip Journal",
  "entry": "index.html",
  "description": "A travel journal with photos and notes.",
  "created": "2026-12-11T10:00:00Z",
  "icons": [{ "src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable" }],
  "storage": {
    "document": { "localStorage": ["entry.*"], "indexedDB": ["journal/photos"] },
    "retained": { "localStorage": ["ui.*"] }
  },
  "permissions": {
    "camera": "Add photos to your entries"
  }
}
```

| Field | Rule |
|---|---|
| `spec_version` | `"0.2"` |
| `id` | Reverse-domain, lowercase, letters/digits/dots/hyphens, two or more parts. A domain the user controls, or `me.<their-handle>.<app-name>`. **Never** `com.example.*` / `org.example.*`. Never change it for an existing app. |
| `version` | SemVer. New app: `1.0.0`. |
| `title` | 1–200 characters; suggested as the name when the user adds it to their library. |
| `entry` | The HTML file, relative, ending in `.html`. |
| `created` | When **this version** was made (ISO 8601). Set it to now whenever you raise `version`. |
| `icons` | A **512×512 PNG, full bleed**: the colour reaches every edge; no rounded corners, frame, shadow or transparent margin (viewers round it themselves). Finder, Explorer and Files show only a PNG or JPEG: an SVG-only bundle gets the viewer's generic icon there. |
| `viewport` | Optional hints: `preferred_width`/`height`, `min_width`/`height` (100–10000), `orientation` (`"portrait"`, `"landscape"`, `"any"`). Set `min_width` only if the layout truly can't go narrower. |

Your own data goes under a reverse-domain key you control
(`"me.ada": {…}`). No secrets in the manifest: anyone with the file can
read it.

## Storage: inside the file, or on the device

Use plain `localStorage` and IndexedDB. **The manifest decides where data
lives**:

- **Document data** (`storage.document`): the user's **content** — notes,
  entries, drawings, photos. Saved **inside the file**; travels when the file
  is copied or shared. `localStorage`: an exact key (`"todos"`) or a prefix
  ending in `*` (`"doc.*"`). IndexedDB: `"database/store"` or `"database/*"`.
  Blobs (photos, audio) are saved as their own entries.
- **Everything not listed** stays in the viewer on this device and never
  enters the file: settings, scores, caches, **sign-in tokens**. A forgotten
  key fails safe.
- **Retained** (`storage.retained`): non-sensitive device data that should
  **survive an update** — theme, text size, levels, high scores. All other
  device data is cleared when the app is updated.
- **Never** list tokens, passwords, API keys or caches as document data or
  retained. A bare `"*"` is rejected.
- `"storage": "none"`: nothing is kept; `localStorage` throws and
  `indexedDB` is undefined. Keep state in variables.
- Save as you go (and on `visibilitychange`). Version your data
  (`schemaVersion`) and migrate old data when the app opens.

## Permissions

Declare every capability in `permissions`; anything undeclared is denied.
The user is asked when the file opens. **If a capability is denied, the API
fails as on the web — handle it** and keep working.

| Key | Unlocks |
|---|---|
| `internet` | Network access. Prefer a site list: `{ "justification": "…", "origins": ["api.example.com"] }`. Default: no internet. |
| `camera`, `microphone` | `getUserMedia`. For a camera, list the cameras (`enumerateDevices()` after access is allowed), let the user pick, and try the next if one gives no picture: the default camera may show nothing. |
| `geolocation` | `navigator.geolocation` |
| `nearby` | Messages with pwebs on nearby devices over Bluetooth (below) |
| `notifications` | Notifications **while the pweb is open** |
| `clipboard_read` | Reading the clipboard (a Paste button) |

A string value is the justification the user sees: `"camera": "Add photos
to your entries"`. No permission needed for: copying to the clipboard after
a click, the screen wake lock, speech synthesis, fullscreen.

## The sandbox: what works, what doesn't

**Works:** HTML, CSS, modern JavaScript (ES modules), Canvas, WebGL,
WebAssembly, Web Audio, `<audio>`/`<video>` from bundle files, Web Workers,
Web Crypto, `fetch()` of the bundle's own files, file pickers
(`<input type="file">`), downloads (`<a download href="blob:…">`), drag and
drop, fullscreen.

**Doesn't (by design):**
- **No remote scripts, CDN libraries, Google Fonts, analytics or iframes** —
  bundle everything locally. Even with `internet`, scripts never load from
  the network.
- No `eval`, `new Function` or string `setTimeout`.
- No `<form>` submission — handle `submit` in JS. No service workers. No
  running in the background: a pweb runs only while open.
- No Web Bluetooth, WebUSB, WebSerial — use `nearby` for device to device.
- No speech recognition. No navigating away: links open in the user's
  browser after a prompt.
- **Don't use `alert`/`confirm`/`prompt`** — use your own `<dialog>`. Don't
  use `beforeunload`.

## Phones

Pwebs run full screen on phones. Design mobile first:
`<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">`,
pad content with `env(safe-area-inset-*)`, tap targets at least 44 px, work
from about 340 px wide. Don't disable zoom with `user-scalable=no`. For a
full-screen game, put `touch-action: none` on the whole game screen (not
only the canvas), and keep menus scrollable.

## Nearby: games and remotes across devices

Copies of a pweb (a game) or different pwebs (a remote and a display) on
nearby phones and computers talk over Bluetooth, offline. The viewer does
discovery, pairing, encryption and transport; you send JSON messages.

```js
const nearby = navigator.portableweb?.nearby;      // undefined if not allowed

// Host (the referee and single source of truth)
const session = await nearby.host({ name: playerName, maxPeers: 7 });
session.addEventListener("peerrequest", (e) => {
  // Show e.code prominently next to Accept / Reject; the other screen shows the same code.
  showJoinRequest(e.peer.name, e.code, () => e.accept(), () => e.reject());
});
session.addEventListener("peerconnected", (e) => session.send(e.peer.id, { type: "welcome", state: fullState() }));
session.addEventListener("message", (e) => handleMove(e.peerId, e.data));   // validate everything

// Joiner
const hosts = await nearby.discover({ timeoutMs: 4000 });   // let the user pick
const conn = await nearby.connect(hosts[0].id, { name: playerName });
showCode(conn.code);
conn.addEventListener("message", (e) => applyState(e.data));
await conn.accepted;                                        // throws if rejected
```

- Star topology: joiners talk only to the host. `maxPeers` defaults to 1;
  up to 7. Messages ≤ 60 KB, ≤ 50 per second; Bluetooth is slowish (turns,
  taps, game state — not video).
- Send full state (not only changes) so late joiners resync. Keep secrets
  (cards) on the host and `send` each to its owner.
- Two different pwebs meet by naming the same `service`
  (`"com.acme.quiz"`); each side sees the other's `id`, `version`, `title`
  and decides whom to accept.
- `remember: true` pairs two devices once — only for a display and its
  remote or similar, never for games with whoever is in the room.
- **Always offer a one-device fallback** (pass-and-play, solo).

## Changing an existing `.pweb`

- **Same app** ("fix / change / add to this"): **keep the `id`**, **raise
  `version`** (patch for fixes, minor for features, major when stored data
  changes shape — then migrate it), set `created` to now, and **keep
  `userdata/` byte for byte**. The user's viewer offers it as an update and
  keeps their content.
- **New app** ("make a new one like this"): new `id`, `1.0.0`, no
  `userdata/`.
- Tell the user the new version and what updating clears: device data that
  isn't retained (for example, they'll sign in again).

## Packing

With the free [`pweb.py`](https://raw.githubusercontent.com/portableweb/spec/main/scripts/pweb.py) (fetch it from GitHub — code sandboxes
usually allow it; copy also at https://portableweb.org/tools/pweb.py):

```sh
python3 pweb.py pack my-app/ my-app.pweb                   # new bundle
python3 pweb.py pack my-app/ my-app.pweb --keep-userdata   # edited bundle: keep the user's data
python3 pweb.py validate my-app.pweb
python3 pweb.py bump my-app/ minor                         # raise version, set created
```

Or with Python's `zipfile`: write `mimetype` first with `ZIP_STORED`, then
every other file (images and fonts stored, the rest deflated). Or with
`zip`, from inside the folder:

```sh
printf 'application/vnd.portableweb+zip' > mimetype
zip -X -0 ../my-app.pweb mimetype
zip -X -r ../my-app.pweb . -x mimetype -x '.*' -x '__MACOSX/*'
```

### Self-check (when you can't download `pweb.py`)

Many code sandboxes have no internet. Save this as `selfcheck.py` and run
`python3 selfcheck.py my-app.pweb`: it checks what most often goes wrong
(no downloads, standard library only). `pweb.py validate` does more, and
the two agree on errors.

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

## Checklist

- [ ] `mimetype` first and uncompressed; `manifest.json` with the five
      required fields; the entry file exists.
- [ ] A unique, stable `id` (not `example`); `version` and `created` set.
- [ ] A 512×512 full-bleed PNG icon.
- [ ] No remote scripts, fonts or iframes; no `eval`; no `alert`.
- [ ] Every capability declared with a justification, and denial handled.
- [ ] The user's content listed in `storage.document`; settings and
      progress in `storage.retained`; no secrets in either.
- [ ] Works at phone width and with touch.
- [ ] Nearby: host is the referee, the code is shown on both sides, a
      one-device fallback exists.
- [ ] Editing: same `id`, higher `version`, `userdata/` kept.
- [ ] Checked with `pweb.py validate` or the self-check: no errors.
- [ ] Told the user what it does, its `id`, its permissions, where data is
      saved, and that viewers are at portableweb.org/viewers.
