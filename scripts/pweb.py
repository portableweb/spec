#!/usr/bin/env python3
"""pweb.py — pack, unpack, validate and inspect PortableWeb (.pweb) files.

One file, Python 3.8+, no dependencies. Written for AI tools and developers.

    python3 pweb.py pack     <folder> <out.pweb> [--keep-userdata]
    python3 pweb.py unpack   <file.pweb> <folder>
    python3 pweb.py validate <file.pweb | folder>
    python3 pweb.py hash     <file.pweb>                  # application digest (app hash)
    python3 pweb.py info     <file.pweb>
    python3 pweb.py bump     <folder> patch|minor|major   # raise "version", date it ("created")

pack      Writes `mimetype` first (stored, no extra field), then every file in
          sorted order. Skips junk (.DS_Store, .git, __MACOSX, dotfiles).
          Leaves `userdata/` out unless --keep-userdata: use it when
          repacking an *edited* bundle so the user's saved data goes back in.
          Validates first and refuses to pack a bundle with errors.
unpack    Extracts safely (no `..`, no absolute paths) and keeps `userdata/`,
          so `pack --keep-userdata` round-trips an edit.
validate  Errors (the viewer will refuse the file) and warnings (it opens,
          but something is likely wrong: remote scripts, eval, undeclared
          capabilities, a missing 512 px icon...). Exit code 1 on errors.
hash      The application digest: SHA-256 over every entry outside
          `userdata/` (names NFC, sorted by UTF-8 bytes, each name and data
          prefixed with its u64 big-endian length). Equal hash = same app.
bump      Raises the SemVer version in manifest.json, sets "created" to now
          (the manifest describes this version) and prints old -> new.

Spec: https://portableweb.org/spec/   Authoring guide: AUTHORING.md
"""
import datetime
import hashlib
import io
import json
import os
import re
import struct
import sys
import unicodedata
import urllib.parse
import zipfile

MIMETYPE = b"application/vnd.portableweb+zip"
JUNK_NAMES = {".DS_Store", "Thumbs.db", "desktop.ini", "__MACOSX", ".git"}
STORED_EXT = re.compile(r"\.(png|jpe?g|gif|webp|avif|mp4|webm|mov|mp3|ogg|oga|m4a|aac|woff2?|zip|gz|br|pweb)$", re.I)
ID_RE = re.compile(r"^[a-z0-9]+(\.[a-z0-9-]+)+$")
SEMVER_RE = re.compile(r"^(\d+)\.(\d+)\.(\d+)(-[0-9A-Za-z-]+(\.[0-9A-Za-z-]+)*)?(\+[0-9A-Za-z-]+(\.[0-9A-Za-z-]+)*)?$")
RESERVED = ("mimetype", "manifest.json", "META-INF/", ".well-known/", "userdata/")
KNOWN_PERMISSIONS = {
    "internet", "camera", "microphone", "geolocation", "fullscreen", "nearby",
    "clipboard_write", "clipboard_read", "notifications", "peers",
    # deprecated aliases, still read by viewers
    "internet.read", "internet.write", "network", "storage",
}
CAPABILITY_HINTS = [  # (permission, regex in code, what it is)
    ("camera", r"getUserMedia\s*\(\s*\{[^}]*video", "getUserMedia({video})"),
    ("microphone", r"getUserMedia\s*\(\s*\{[^}]*audio", "getUserMedia({audio})"),
    ("geolocation", r"navigator\.geolocation", "navigator.geolocation"),
    ("nearby", r"portableweb\??\.\s*nearby|portableweb\?\.nearby", "navigator.portableweb.nearby"),
    ("internet", r"\bfetch\s*\(\s*['\"`]https?://|new\s+WebSocket\s*\(\s*['\"`]wss?://|XMLHttpRequest", "fetch/WebSocket to a website"),
    ("notifications", r"\bNotification\b", "Notification"),
    ("clipboard_read", r"clipboard\s*\.\s*read(Text)?\s*\(", "navigator.clipboard.read/readText"),
]
FIXED_TIME = (1980, 1, 1, 0, 0, 0)

# The limits bundles should stay within (CONTAINER.md §4.2).
LIMITS = {
    "entries": 20_000,
    "entry_bytes": 512 * 1024 * 1024,
    "total_bytes": 2 * 1024 * 1024 * 1024,
    "name_bytes": 1024,
    "depth": 32,
    "ratio": 200,            # uncompressed ÷ compressed, per entry …
    "ratio_floor": 1024 * 1024,  # … once it is over 1 MB uncompressed
}


# ---------------------------------------------------------------- helpers

def die(msg):
    sys.exit(f"pweb: {msg}")


def is_junk(name):
    base = name.rsplit("/", 1)[-1]
    return base in JUNK_NAMES or base.startswith("._") or base.startswith(".")


def safe_path(name):
    """A bundle path (CONTAINER.md §4.2): relative, forward slashes, no '.' or
    '..' (also percent-encoded), no drive letter, no control characters."""
    if not name or name.startswith("/") or "\\" in name or re.search(r"[\x00-\x1f\x7f]", name):
        return False
    if re.match(r"^[A-Za-z]:", name):
        return False
    parts = name.rstrip("/").split("/")
    if len(parts) > LIMITS["depth"] or len(name.encode("utf-8")) > LIMITS["name_bytes"]:
        return False
    for part in parts:
        decoded = part
        for _ in range(3):
            if "%" not in decoded:
                break
            decoded = urllib.parse.unquote(decoded)
        if part in ("", ".", "..") or decoded in (".", "..") or "/" in decoded or "\\" in decoded:
            return False
    return True


def is_userdata(name):
    return name == "userdata" or name.startswith("userdata/")


def folder_files(src, keep_userdata):
    out = []
    for root, dirs, names in os.walk(src):
        dirs[:] = sorted(d for d in dirs if not is_junk(d))
        for n in sorted(names):
            if is_junk(n):
                continue
            rel = os.path.relpath(os.path.join(root, n), src).replace(os.sep, "/")
            if rel == "mimetype" or (is_userdata(rel) and not keep_userdata):
                continue
            out.append(rel)
    return out


def app_digest(entries):
    """entries: iterable of (name, bytes). Directories and userdata/ are skipped."""
    items = []
    for name, data in entries:
        if name.endswith("/") or is_userdata(name):
            continue
        key = unicodedata.normalize("NFC", name).encode("utf-8")
        items.append((key, data))
    items.sort(key=lambda x: x[0])
    h = hashlib.sha256()
    for key, data in items:
        h.update(struct.pack(">Q", len(key)))
        h.update(key)
        h.update(struct.pack(">Q", len(data)))
        h.update(data)
    return h.hexdigest()



def png_edge_alpha(data):
    """Alpha (0-255) at the corners and edge midpoints of an 8-bit PNG, or None if unknown.

    Enough of a PNG decoder (stdlib zlib) to tell whether an icon is drawn
    full-bleed: transparent corners mean a rounded tile or margins.
    """
    import zlib
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    pos, idat, w = 8, b"", 0
    ctype = depth = interlace = None
    trns = None
    while pos + 8 <= len(data):
        length, kind = struct.unpack(">I4s", data[pos:pos + 8])
        body = data[pos + 8:pos + 8 + length]
        if kind == b"IHDR":
            w, hgt, depth, ctype, _, _, interlace = struct.unpack(">IIBBBBB", body)
        elif kind == b"IDAT":
            idat += body
        elif kind == b"tRNS":
            trns = body
        elif kind == b"IEND":
            break
        pos += 12 + length
    if depth != 8 or interlace or ctype not in (0, 2, 3, 4, 6) or not w:
        return None
    if ctype in (0, 2) or (ctype == 3 and trns is None):
        return [255] * 8
    bpp = {3: 1, 4: 2, 6: 4}[ctype]
    try:
        raw = zlib.decompress(idat)
    except zlib.error:
        return None
    stride = w * bpp
    rows, prev, i = [], bytearray(stride), 0
    while i < len(raw):
        f, line = raw[i], bytearray(raw[i + 1:i + 1 + stride])
        i += 1 + stride
        for x in range(stride):
            a = line[x - bpp] if x >= bpp else 0
            b_ = prev[x]
            c = prev[x - bpp] if x >= bpp else 0
            if f == 1:
                line[x] = (line[x] + a) & 255
            elif f == 2:
                line[x] = (line[x] + b_) & 255
            elif f == 3:
                line[x] = (line[x] + ((a + b_) >> 1)) & 255
            elif f == 4:
                pa, pb, pc = abs(b_ - c), abs(a - c), abs(a + b_ - 2 * c)
                line[x] = (line[x] + (a if pa <= pb and pa <= pc else b_ if pb <= pc else c)) & 255
        rows.append(line)
        prev = line
    h = len(rows)
    if not h:
        return None

    def alpha(x, y):
        px = rows[y][x * bpp:(x + 1) * bpp]
        if ctype == 6:
            return px[3]
        if ctype == 4:
            return px[1]
        return trns[px[0]] if px[0] < len(trns) else 255

    pts = [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1), (w // 2, 0), (w // 2, h - 1), (0, h // 2), (w - 1, h // 2)]
    return [alpha(x, y) for x, y in pts]

# ---------------------------------------------------------------- reading a bundle

class Bundle:
    """A .pweb file or an unpacked folder, read the same way."""

    def __init__(self, path):
        self.path = path
        self.is_file = os.path.isfile(path)
        self.errors, self.warnings = [], []
        if self.is_file:
            try:
                self.zip = zipfile.ZipFile(path)
            except zipfile.BadZipFile:
                die(f"{path} is not a ZIP file")
            self.names = [i.filename for i in self.zip.infolist()]
        else:
            if not os.path.isdir(path):
                die(f"{path} not found")
            self.zip = None
            self.names = folder_files(path, keep_userdata=True)

    def read(self, name):
        if self.zip:
            return self.zip.read(name)
        with open(os.path.join(self.path, name), "rb") as f:
            return f.read()

    def exists(self, name):
        return name in self.names

    def entries(self):
        for n in self.names:
            if not n.endswith("/"):
                yield n, self.read(n)


def check_container(b):
    if not b.zip:
        return
    infos = b.zip.infolist()
    first = infos[0] if infos else None
    if not first or first.filename != "mimetype":
        b.errors.append("`mimetype` must be the first entry")
    else:
        if first.compress_type != zipfile.ZIP_STORED:
            b.errors.append("`mimetype` must be stored (not compressed)")
        # CONTAINER §4.3: no extra field in the *local* header (the central
        # record may carry one, e.g. ZIP64).
        b.zip.fp.seek(first.header_offset + 28)
        if int.from_bytes(b.zip.fp.read(2), "little"):
            b.errors.append("`mimetype` must have no extra field in its local header")
        if b.zip.read("mimetype") != MIMETYPE:
            b.errors.append("`mimetype` must contain exactly application/vnd.portableweb+zip (no newline)")
    # CONTAINER.md §4.1–4.2 — the same rules the reference viewer applies at
    # open (security review 2026-11-15 H2, H3).
    seen, seen_case, total = {}, {}, 0
    if len(infos) > LIMITS["entries"]:
        b.errors.append(f"more than {LIMITS['entries']} entries")
    for i in infos:
        n = i.filename
        if not safe_path(n):
            b.errors.append(f"unsafe or too long/deep path: {n!r}")
        key = unicodedata.normalize("NFC", n).rstrip("/")
        if key in seen:
            if seen[key] == n:
                b.errors.append(f"duplicate entry: {n}")
            else:
                b.errors.append(f"look-alike names (equal after Unicode NFC): {seen[key]!r} and {n!r}")
        else:
            seen[key] = n
            low = key.lower()
            if low in seen_case and seen_case[low] != key:
                b.warnings.append(f"names differ only in case ({seen_case[low]}, {n}); unpacking on macOS/Windows merges them")
            seen_case.setdefault(low, key)
        if i.flag_bits & 0x41:
            b.errors.append(f"encrypted entry: {n}")
        if i.compress_type not in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED):
            b.errors.append(f"compression method {i.compress_type} (only STORED and DEFLATE): {n}")
        if not n.isascii() and not (i.flag_bits & 0x800):
            b.errors.append(f"non-ASCII name not marked as UTF-8: {n!r}")
        if i.create_system in (3, 19) and ((i.external_attr >> 16) & 0o170000) == 0o120000:
            b.errors.append(f"symbolic link: {n}")
        if i.file_size > LIMITS["entry_bytes"]:
            b.errors.append(f"entry larger than {LIMITS['entry_bytes'] // 2**20} MB: {n}")
        if i.file_size > LIMITS["ratio_floor"] and i.file_size > i.compress_size * LIMITS["ratio"]:
            b.errors.append(f"expands more than {LIMITS['ratio']}× (refused as a possible zip bomb): {n}")
        total += i.file_size
    if total > LIMITS["total_bytes"]:
        b.errors.append(f"contents larger than {LIMITS['total_bytes'] // 2**30} GB")
    if not b.errors:
        try:
            bad = b.zip.testzip()  # every entry's CRC-32, and its local header name
        except Exception as e:  # noqa: BLE001 — a bad header, a bad stream
            bad = f"? ({e})"
        if bad:
            b.errors.append(f"damaged entry (checksum or header mismatch): {bad}")


def check_manifest(b):
    if not b.exists("manifest.json"):
        b.errors.append("manifest.json is missing at the root")
        return None
    try:
        m = json.loads(b.read("manifest.json").decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as e:
        b.errors.append(f"manifest.json is not valid UTF-8 JSON: {e}")
        return None
    if not isinstance(m, dict):
        b.errors.append("manifest.json must be a JSON object")
        return None

    if not re.fullmatch(r"\d+\.\d+", str(m.get("spec_version", ""))):
        b.errors.append('spec_version must be "MAJOR.MINOR" (use "0.2")')
    elif str(m.get("spec_version")) == "0.1":
        b.warnings.append('spec_version "0.1" is the old format: write "0.2" (https://portableweb.org/authoring-essentials.md)')
    if not ID_RE.match(str(m.get("id", ""))):
        b.errors.append("id must be lowercase reverse-domain, e.g. org.example.my-app")
    elif re.match(r"^(org|com|net)\.example\.", str(m.get("id"))):
        b.warnings.append("id uses example.* (for documentation only): use a domain you control, or me.<name>.<app>")
    if not SEMVER_RE.match(str(m.get("version", ""))):
        b.errors.append("version must be SemVer, e.g. 1.0.0")
    title = m.get("title")
    if not isinstance(title, str) or not (1 <= len(title) <= 200):
        b.errors.append("title must be 1-200 characters")
    entry = m.get("entry")
    if not isinstance(entry, str) or entry.startswith("/") or not re.search(r"\.html?$", entry, re.I):
        b.errors.append("entry must be a relative .html path")
    elif not b.exists(entry):
        b.errors.append(f"entry file {entry!r} is not in the bundle")
    created = m.get("created")
    if created is None:
        b.warnings.append('no "created" date: set it to when this version was made (ISO 8601)')
    elif not isinstance(created, str) or not _iso_date(created):
        b.warnings.append('"created" should be an ISO 8601 date-time, e.g. 2026-11-28T13:40:00Z')

    perms = m.get("permissions", {})
    if perms and not isinstance(perms, dict):
        b.warnings.append("permissions should be an object; it is ignored")
        perms = {}
    for k, v in (perms or {}).items():
        if k not in KNOWN_PERMISSIONS:
            b.warnings.append(f"unknown permission {k!r} (ignored by viewers)")
        if k in ("internet.read", "internet.write", "network"):
            b.warnings.append(f"{k!r} is deprecated; write \"internet\"")
        if k == "storage":
            b.warnings.append('permissions.storage is the old 0.1 form: use the top-level "storage" declaration')
        if k == "internet" and isinstance(v, dict) and "origins" in v:
            for o in v["origins"] if isinstance(v["origins"], list) else []:
                if not isinstance(o, str) or o.strip() == "*" or "/" in o.replace("https://", "").replace("http://", ""):
                    b.warnings.append(f"bad origins entry {o!r} (fails closed)")
        if k == "internet" and not (isinstance(v, dict) and v.get("origins")):
            b.warnings.append("internet has no origins list (any site); list the sites if you can")
        if v is True or (isinstance(v, dict) and not v.get("justification")):
            b.warnings.append(f"permission {k!r} has no justification; the user sees it")

    if "icon" in m and "icons" not in m:
        b.warnings.append('"icon" is the old 0.1 form: use "icons" with a 512x512 PNG')

    storage = m.get("storage")
    if isinstance(storage, dict):
        for section in ("document", "retained"):
            sec = storage.get(section)
            if sec is None:
                continue
            if not isinstance(sec, dict):
                b.warnings.append(f"storage.{section} should be an object")
                continue
            for api, pats in sec.items():
                if api not in ("localStorage", "indexedDB"):
                    b.warnings.append(f"storage.{section}.{api}: unknown store (localStorage or indexedDB)")
                    continue
                if section == "retained" and api == "indexedDB":
                    b.warnings.append("storage.retained.indexedDB is not supported yet; use localStorage keys")
                for p in pats if isinstance(pats, list) else []:
                    if p == "*":
                        b.errors.append(f'storage.{section}.{api}: a bare "*" is not allowed; list your keys')
                    if api == "indexedDB" and "/" not in str(p):
                        b.warnings.append(f"storage.{section}.indexedDB {p!r} should be \"database/store\" or \"database/*\"")
                    if re.search(r"token|secret|password|auth|session", str(p), re.I):
                        b.warnings.append(f"storage.{section} lists {p!r}: never list tokens or sign-in data")
    elif storage not in (None, "none"):
        b.warnings.append('storage should be an object or "none"')

    icons = m.get("icons") or []
    has512 = False
    for ic in icons if isinstance(icons, list) else []:
        src = isinstance(ic, dict) and ic.get("src")
        if src and not b.exists(src):
            b.errors.append(f"icon {src!r} is not in the bundle")
        if isinstance(ic, dict) and "512" in str(ic.get("sizes", "")) and str(src).lower().endswith(".png") and ic.get("purpose", "any") != "maskable":
            has512 = True
        if src and b.exists(src) and str(src).lower().endswith(".png"):
            edges = png_edge_alpha(b.read(src))
            if edges and min(edges[:4]) < 250:
                b.warnings.append(f"icon {src!r} has transparent corners: draw it full-bleed (background to every edge, no rounded corners, frame or margins) — viewers round it themselves")
            elif edges and min(edges[4:]) < 250:
                b.warnings.append(f"icon {src!r} has transparent edges: draw it full-bleed — viewers round it themselves")
    if not has512:
        b.warnings.append("no 512x512 PNG icon: file managers and the Library show a blank icon")

    vp = m.get("viewport")
    if isinstance(vp, dict):
        for k in ("preferred_width", "preferred_height", "min_width", "min_height"):
            if k in vp and not (isinstance(vp[k], (int, float)) and 100 <= vp[k] <= 10000):
                b.warnings.append(f"viewport.{k} must be 100-10000 (ignored)")
        if isinstance(vp.get("min_width"), (int, float)) and vp["min_width"] > 480:
            b.warnings.append("viewport.min_width over 480 makes the bundle look shrunken on phones")
    return m


def check_code(b, m):
    perms = set((m or {}).get("permissions", {}) or {})
    if "internet.read" in perms or "internet.write" in perms or "network" in perms:
        perms.add("internet")
    used = set()
    for name in b.names:
        if is_userdata(name):
            continue
        if any(name == r or name.startswith(r) for r in RESERVED[2:4]):
            b.warnings.append(f"{name}: reserved path")
        if not re.search(r"\.(html?|js|mjs|css)$", name, re.I):
            continue
        text = b.read(name).decode("utf-8", "replace")
        if re.search(r"<script[^>]+src\s*=\s*['\"](https?:)?//", text, re.I):
            b.warnings.append(f"{name}: remote <script src> never loads; bundle the library locally")
        if re.search(r"<link[^>]+href\s*=\s*['\"](https?:)?//[^'\"]*(fonts\.googleapis|cdn|unpkg|jsdelivr)", text, re.I):
            b.warnings.append(f"{name}: remote stylesheet/font; bundle it locally")
        if re.search(r"<iframe\b", text, re.I):
            b.warnings.append(f"{name}: <iframe> is not allowed in bundles")
        if re.search(r"\beval\s*\(|new\s+Function\s*\(", text):
            b.warnings.append(f"{name}: eval / new Function is blocked (no 'unsafe-eval')")
        if re.search(r"serviceWorker\.register", text):
            b.warnings.append(f"{name}: service workers are refused (not needed offline)")
        if re.search(r"(?:\bwindow\.|(?<![\w$.]))(?:alert|confirm|prompt)\s*\(", text):
            b.warnings.append(f"{name}: alert/confirm/prompt show as plain system dialogs; ask in an in-page <dialog> instead (AUTHORING.md §6)")
        if re.search(r"[\"']beforeunload[\"']|\bonbeforeunload\b", text):
            b.warnings.append(f"{name}: a beforeunload warning isn't needed; the viewer saves on close (AUTHORING.md §6)")
        for perm, rx, what in CAPABILITY_HINTS:
            if re.search(rx, text):
                used.add((perm, what))
    for perm, what in sorted(used):
        if perm not in perms:
            b.warnings.append(f"code uses {what} but the manifest doesn't declare {perm!r}")
    if any(is_userdata(n) for n in b.names) and not b.is_file:
        b.warnings.append("folder has userdata/: `pack` leaves it out unless --keep-userdata")


def validate(path, quiet=False):
    b = Bundle(path)
    check_container(b)
    m = check_manifest(b)
    check_code(b, m)
    if not quiet:
        for e in b.errors:
            print(f"error:   {e}")
        for w in dict.fromkeys(b.warnings):
            print(f"warning: {w}")
        if m and not b.errors:
            print(f"ok: {m.get('title')} {m.get('version')} ({m.get('id')})" + (f" — {len(set(b.warnings))} warning(s)" if b.warnings else ""))
    return b, m


# ---------------------------------------------------------------- commands

def cmd_pack(src, out, keep_userdata=False):
    if not os.path.isfile(os.path.join(src, "manifest.json")):
        die(f"{src} has no manifest.json")
    b, m = validate(src, quiet=True)
    if b.errors:
        for e in b.errors:
            print(f"error:   {e}")
        die("not packed (fix the errors above)")
    files = folder_files(src, keep_userdata)
    nfc = {}
    for rel in files:
        if not safe_path(rel):
            die(f"unsafe path {rel!r}")
        key = unicodedata.normalize("NFC", rel)
        if key in nfc:
            die(f"look-alike file names (equal after Unicode NFC): {nfc[key]!r} and {rel!r} — rename one")
        nfc[key] = rel
    if os.path.dirname(out):
        os.makedirs(os.path.dirname(out), exist_ok=True)   # e.g. a new packed/ folder
    tmp = out + ".tmp"
    with zipfile.ZipFile(tmp, "w") as z:
        info = zipfile.ZipInfo("mimetype", date_time=FIXED_TIME)
        info.compress_type = zipfile.ZIP_STORED
        z.writestr(info, MIMETYPE)
        for rel in files:
            info = zipfile.ZipInfo(rel, date_time=FIXED_TIME)
            info.compress_type = zipfile.ZIP_STORED if STORED_EXT.search(rel) else zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            with open(os.path.join(src, rel), "rb") as f:
                z.writestr(info, f.read())
    os.replace(tmp, out)
    for w in dict.fromkeys(b.warnings):
        print(f"warning: {w}")
    ud = sum(1 for f in files if is_userdata(f))
    print(f"packed {len(files) + 1} entries -> {out}" + (f" (with {ud} userdata entries)" if ud else ""))
    print(f"{m['title']} {m['version']} ({m['id']})  app hash {cmd_hash(out, quiet=True)}")


def cmd_unpack(src, dest):
    with zipfile.ZipFile(src) as z:
        for i in z.infolist():
            if not safe_path(i.filename):
                die(f"refusing unsafe path {i.filename!r}")
        os.makedirs(dest, exist_ok=True)
        root = os.path.realpath(dest)
        n = 0
        for i in z.infolist():
            if i.filename == "mimetype" or i.filename.endswith("/"):
                continue
            target = os.path.realpath(os.path.join(dest, i.filename))
            if not target.startswith(root + os.sep):
                die(f"refusing {i.filename!r}")
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "wb") as f:
                f.write(z.read(i))
            n += 1
    print(f"unpacked {n} files -> {dest}  (repack an edit with: pack --keep-userdata)")


def cmd_hash(path, quiet=False):
    b = Bundle(path)
    if b.is_file:
        d = app_digest(b.entries())
    else:
        # A folder hashes as its packed form would: with the mimetype entry.
        d = app_digest([("mimetype", MIMETYPE)] + [(n, b.read(n)) for n in b.names])
    if not quiet:
        print(d)
    return d


def cmd_info(path):
    b, m = validate(path, quiet=True)
    if not m:
        die("no readable manifest")
    ud = [n for n in b.names if is_userdata(n) and not n.endswith("/")]
    print(f"title:    {m.get('title')}")
    print(f"id:       {m.get('id')}")
    print(f"version:  {m.get('version')}")
    print(f"app hash: {cmd_hash(path, quiet=True)}")
    print(f"entries:  {len(b.names)}" + (f"  (content: {len(ud)} entries in userdata/)" if ud else "  (no content)"))
    perms = m.get("permissions") or {}
    print("asks for: " + (", ".join(perms) if perms else "nothing"))
    st = m.get("storage") or {}
    if isinstance(st, dict):
        for sec in ("document", "retained"):
            if st.get(sec):
                print(f"{sec}: {json.dumps(st[sec])}")


def _iso_date(s):
    try:
        datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))
        return True
    except ValueError:
        return False


def cmd_bump(folder, part):
    p = os.path.join(folder, "manifest.json")
    with open(p, encoding="utf-8") as f:
        text = f.read()
    m = json.loads(text)
    v = SEMVER_RE.match(str(m.get("version", "")))
    if not v:
        die("manifest version is not SemVer")
    major, minor, patch = int(v.group(1)), int(v.group(2)), int(v.group(3))
    if part == "major":
        new = f"{major + 1}.0.0"
    elif part == "minor":
        new = f"{major}.{minor + 1}.0"
    elif part == "patch":
        new = f"{major}.{minor}.{patch + 1}" if not v.group(4) else f"{major}.{minor}.{patch}"
    else:
        die("bump patch|minor|major")
    old = m["version"]
    text = re.sub(r'("version"\s*:\s*)"' + re.escape(old) + '"', r'\g<1>"' + new + '"', text, count=1)
    # "created" is when this version was made (MANIFEST §4): date the new one.
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if "created" in m:
        text = re.sub(r'("created"\s*:\s*)"(?:[^"\\]|\\.)*"', lambda g: g.group(1) + '"' + now + '"', text, count=1)
    else:
        text = re.sub(r'^([ \t]*)("version"\s*:\s*"' + re.escape(new) + '")', lambda g: f'{g.group(1)}{g.group(2)},\n{g.group(1)}"created": "{now}"', text, count=1, flags=re.M)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)
    json.loads(text)  # still valid JSON
    print(f"{old} -> {new} (created {now})")


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    flags = {a for a in argv if a.startswith("--")}
    if not args or args[0] in ("-h", "help"):
        print(__doc__)
        return
    cmd, rest = args[0], args[1:]
    if cmd == "pack" and len(rest) == 2:
        cmd_pack(rest[0], rest[1], "--keep-userdata" in flags)
    elif cmd == "unpack" and len(rest) == 2:
        cmd_unpack(rest[0], rest[1])
    elif cmd == "validate" and len(rest) == 1:
        b, _ = validate(rest[0])
        sys.exit(1 if b.errors else 0)
    elif cmd == "hash" and len(rest) == 1:
        cmd_hash(rest[0])
    elif cmd == "info" and len(rest) == 1:
        cmd_info(rest[0])
    elif cmd == "bump" and len(rest) == 2:
        cmd_bump(rest[0], rest[1])
    else:
        print(__doc__)
        sys.exit(2)


if __name__ == "__main__":
    main(sys.argv[1:])
