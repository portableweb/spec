# PortableWeb Examples

Reference bundles demonstrating the PortableWeb format.

## hello.pweb

A minimal PortableWeb bundle (format version 0.2):

- `mimetype` — identifies this as a PortableWeb bundle (uncompressed, first entry)
- `manifest.json` — bundle metadata: `spec_version` `"0.2"`, id, version, title, `created`, icons, `"storage": "none"`
- `index.html` — the entry page; renders a small welcome with a live clock and a tap-to-count interaction
- `icons/icon-512.png` (full-bleed, what file managers show) and `icons/icon.svg`

This bundle proves the format end-to-end: container layout, manifest schema,
HTML/CSS/JS execution in the sandbox.

### Inspect it

A `.pweb` is just a ZIP, so any standard tool can look inside:

```bash
# List contents
unzip -lv hello.pweb

# Extract everything
unzip hello.pweb -d hello-extracted/

# Read a single file without extracting
unzip -p hello.pweb manifest.json
```

### Open it

Open it with a PortableWeb viewer from [portableweb.org/viewers](https://portableweb.org/viewers/).
To preview the contents in a browser instead:

```bash
unzip hello.pweb -d /tmp/hello && open /tmp/hello/index.html
```

(This bypasses the viewer's sandbox. Treat it as a preview only.)

### Build it yourself

The unpacked source is in `hello-source/`. To rebuild the bundle:

```bash
python3 ../scripts/pweb.py pack hello-source hello.pweb
python3 ../scripts/pweb.py validate hello.pweb
```

`pweb.py` validates the manifest and writes the correct ZIP layout (mimetype
first, uncompressed, no extra fields). `../scripts/build-pweb.sh` does the
layout only, with `zip`.

## More examples coming

Future bundles in this directory will demonstrate:
- A complete interactive presentation
- A small game using Canvas / WebGL
- A bundle with persistent local storage
- A bundle that requests permissions
- A signed bundle

If you build something interesting in `.pweb`, open a PR.
