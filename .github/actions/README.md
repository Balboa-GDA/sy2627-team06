# Build tool (our own copy)

`godot-export/` is a copy of a free, open-source GitHub Action made by
Endless Access. It downloads Godot and exports the web build. It lives here so
our builds never depend on anyone else's repository staying online. It is MIT
licensed; the folder keeps its LICENSE.

| Folder | Copied from | Version |
|---|---|---|
| `godot-export/` | github.com/endlessm/godot-export-action | v3 (9184f4b) |

Our one change: if Godot's download site is down, it downloads Godot and the
export templates from Godot's official GitHub releases instead.

Copied Dec 22, 2026. To update it later, copy the newer files over these, keep
the fallback change, update this table, and test on one repo before the template.
