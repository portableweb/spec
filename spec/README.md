# PortableWeb specification — format version 0.2 (draft)

Published at **[portableweb.org/spec/](https://portableweb.org/spec/)**; the files here carry the same text.

| Document | What it is |
| --- | --- |
| [CONTAINER.md](CONTAINER.md) | The file: ZIP layout, `mimetype`, validation, the user-data region and saved changes. |
| [MANIFEST.md](MANIFEST.md) | `manifest.json`: fields, storage declaration, permissions, page interface (`navigator.portableweb`). |
| [AUTHORING-ESSENTIALS.md](AUTHORING-ESSENTIALS.md) | Informative. Everything needed to build a working `.pweb` in one pass — start here if you are an AI tool. |
| [AUTHORING.md](AUTHORING.md) | Informative. The full guide for AI tools and developers. |

Planned companion specifications: the runtime profile (the frozen web-feature subset per version), signing, and the nearby interface.

**Quick reference:** extension `.pweb` · media type `application/vnd.portableweb+zip` · ZIP with `mimetype` first and uncompressed · required: `mimetype`, `manifest.json`, the entry HTML file · permissions declared, everything else denied.

The specification is licensed under [CC-BY 4.0](https://creativecommons.org/licenses/by/4.0/). Pre-release: breaking changes may occur until v1.0, each listed in the changelogs.
