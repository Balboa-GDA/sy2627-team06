#!/usr/bin/env python3
"""Safety checks that run before every web build.

Each problem here has broken a real student project. An ERROR stops the build,
so the last good version stays playable online. A WARNING lets the build go on.

Runs with plain Python (no installs):  python3 .github/scripts/check_project.py
"""

import os
import re
import subprocess
import sys

GODOT_VERSION = os.environ.get("GODOT_VERSION", "4.8")
ALLOWED = tuple(int(x) for x in GODOT_VERSION.split(".")[:2])  # (4, 6)
TEXT_EXTS = {".gd", ".tscn", ".tres", ".godot", ".cfg", ".gdshader", ".json", ".import"}
BIG_FILE_MB = 50
IN_CI = os.environ.get("GITHUB_ACTIONS") == "true"

errors = 0
warnings = 0
summary = []


def report(kind, message, path=None, line=None):
    global errors, warnings
    if kind == "error":
        errors += 1
    else:
        warnings += 1
    where = ""
    if path:
        where = f"file={path}" + (f",line={line}" if line else "")
    if IN_CI:
        print(f"::{kind} {where}::{message}")
    else:
        loc = f"{path}:{line}: " if path and line else (f"{path}: " if path else "")
        print(f"{kind.upper()}: {loc}{message}")
    icon = "❌" if kind == "error" else "⚠️"
    loc = f" (`{path}`" + (f" line {line}" if line else "") + ")" if path else ""
    summary.append(f"- {icon} {message}{loc}")


def tracked_files():
    try:
        out = subprocess.run(["git", "ls-files", "-z"], capture_output=True, check=True)
        return [p for p in out.stdout.decode().split("\0") if p]
    except Exception:
        found = []
        for root, dirs, files in os.walk("."):
            dirs[:] = [d for d in dirs if d not in (".git", ".godot", "build")]
            found += [os.path.relpath(os.path.join(root, f)) for f in files]
        return found


files = tracked_files()

# 1. Git conflict markers left in a file. Godot can't open the file and the game won't start.
marker = re.compile(r"^(<{7}|={7}|>{7})( |$)")
for path in files:
    if os.path.splitext(path)[1] not in TEXT_EXTS or not os.path.isfile(path):
        continue
    with open(path, encoding="utf-8", errors="replace") as f:
        for n, text in enumerate(f, 1):
            if marker.match(text):
                report("error", "Leftover merge conflict marker (<<<<<<<, ======= or >>>>>>>). "
                       "Pick which version to keep, delete the marker lines, then commit again.", path, n)
                break

# 2. Project saved in a newer Godot than the class uses. Opening it in the older one can delete work.
if not os.path.isfile("project.godot"):
    report("error", "project.godot is missing from the top folder of the repo. "
           "The Godot project must be at the top level, not inside another folder.")
else:
    with open("project.godot", encoding="utf-8") as f:
        text = f.read()
    m = re.search(r'config/features=PackedStringArray\("(\d+)\.(\d+)"', text)
    if m:
        saved = (int(m.group(1)), int(m.group(2)))
        if saved > ALLOWED:
            report("error", f"This project was saved in Godot {saved[0]}.{saved[1]}, but the class uses "
                   f"Godot {GODOT_VERSION}. Ask your teacher before going on: opening it in the older "
                   "Godot can silently delete animations and other work.", "project.godot")
        elif saved < ALLOWED:
            # Was it already on the class version before? Then someone opened it in an older Godot
            # (often the one on a home computer), which is the move that silently deletes work.
            was_current = False
            try:
                log = subprocess.run(["git", "log", "--format=%H", "-n", "200", "--", "project.godot"],
                                     capture_output=True, text=True, check=True).stdout.split()
                for sha in log[1:]:
                    old = subprocess.run(["git", "show", f"{sha}:project.godot"],
                                         capture_output=True, text=True).stdout
                    om = re.search(r'config/features=PackedStringArray\("(\d+)\.(\d+)"', old)
                    if om and (int(om.group(1)), int(om.group(2))) >= ALLOWED:
                        was_current = True
                        break
            except Exception:
                pass
            if was_current:
                report("error", f"This project was on Godot {GODOT_VERSION}, but the latest commit saved it in "
                       f"Godot {saved[0]}.{saved[1]}. An older Godot (often one on a home computer) can "
                       f"silently delete animations and other work. Install Godot {GODOT_VERSION} on that "
                       "computer, and ask your teacher before committing again: the last good version "
                       "is still in the history.", "project.godot")
            else:
                report("warning", f"This project was last saved in Godot {saved[0]}.{saved[1]}. Open it in "
                       f"Godot {GODOT_VERSION}, let it convert, check that animations and TileMaps still "
                       "work, then save and commit.", "project.godot")
    if "gl_compatibility" not in text:
        report("warning", "The renderer is not Compatibility. Web builds only work with the "
               "Compatibility renderer, so the online version may show a black screen.", "project.godot")

# 3. Web export preset missing or changed.
if not os.path.isfile("export_presets.cfg"):
    report("error", "export_presets.cfg is missing. Copy it back from the template repo.")
else:
    with open("export_presets.cfg", encoding="utf-8") as f:
        presets = f.read()
    if 'name="Web"' not in presets:
        report("error", 'There is no export preset named "Web". Copy export_presets.cfg back from the template repo.',
               "export_presets.cfg")
    elif 'export_path="build/web/index.html"' not in presets:
        report("error", 'The Web preset must export to build/web/index.html. Copy export_presets.cfg '
               "back from the template repo.", "export_presets.cfg")
    if 'exclude_filter="build/*' not in presets:
        report("warning", 'The Web preset no longer leaves out the build folder (Exclude filter "build/*"), '
               "so each web build packs in about 3 MB of Godot's own files. Copy export_presets.cfg "
               "back from the template repo.", "export_presets.cfg")
    if "variant/thread_support=true" in presets:
        report("error", "Thread support is on in the Web preset. GitHub Pages can't run threaded builds. "
               "Turn it off in Project > Export > Web.", "export_presets.cfg")

# 4. Godot's cache folder committed. It bloats the repo and causes fake changes.
if any(p.startswith(".godot/") for p in files):
    report("warning", "The .godot folder is in the repo. Delete it from GitHub once; .gitignore keeps it out after that.")

# 5. Very large files. GitHub refuses files over 100 MB, and big files slow every download.
for path in files:
    if os.path.isfile(path):
        mb = os.path.getsize(path) / 1_000_000
        if mb > BIG_FILE_MB:
            report("warning", f"Large file ({mb:.0f} MB). Can it be compressed or made smaller?", path)

# 6. Two files whose names differ only by capital letters (Player.png and player.png).
#    Macs and Windows can't hold both in one folder, so one silently overwrites the other.
seen = {}
for path in files:
    key = path.lower()
    if key in seen and seen[key] != path:
        report("error", f"Two files differ only by capital letters: {seen[key]} and {path}. "
               "Macs and Windows computers treat these as the same file. Delete or rename one.", path)
    seen.setdefault(key, path)

# 7. A scene or script points to a file with the wrong capital letters (res://Art/player.png
#    when the file is art/Player.png). Works in Godot on a Mac or Windows, breaks in the web build.
tracked = set(files)
by_lower = {p.lower(): p for p in files}
ref_re = re.compile(r'res://([^"\'\s)\]]+)')
for path in files:
    if os.path.splitext(path)[1] not in {".gd", ".tscn", ".tres", ".godot", ".cfg"} or not os.path.isfile(path):
        continue
    with open(path, encoding="utf-8", errors="replace") as f:
        for n, text in enumerate(f, 1):
            for ref in ref_re.findall(text):
                if ref in tracked or ref.endswith("/"):
                    continue
                real = by_lower.get(ref.lower())
                if real and real != ref:
                    report("error", f'Points to "res://{ref}", but the file is "res://{real}". The capital '
                           "letters must match exactly or the web version can't find it. Fix the name "
                           "in Godot (or rename the file) so they match.", path, n)

# 8. Names Windows can't use. A teammate on Windows couldn't pull the project at all.
bad_chars = set('<>:"\\|?*')
reserved = {"con", "prn", "aux", "nul"} | {f"com{i}" for i in range(1, 10)} | {f"lpt{i}" for i in range(1, 10)}
for path in files:
    for part in path.split("/"):
        stem = part.split(".")[0].lower()
        if (set(part) & bad_chars) or part.endswith((" ", ".")) or stem in reserved:
            report("error", f'"{part}" is a name Windows computers can\'t use, so a teammate on Windows '
                   "couldn't pull the project. Rename it: no < > : \" \\ | ? *, no space or dot at the end, "
                   "and not a name Windows saves for itself (CON, PRN, AUX, NUL, COM1, LPT1...).", path)
            break

# Summary for the Actions page.
title = "### Project checks\n"
if not summary:
    body = "✅ No problems found."
else:
    body = "\n".join(summary)
    if errors:
        body += ("\n\n**The build stopped, so the last working version is still online.** "
                 "Fix the ❌ items, then commit and push again.")
if os.environ.get("GITHUB_STEP_SUMMARY"):
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
        f.write(title + body + "\n")

print(f"{errors} error(s), {warnings} warning(s)")
sys.exit(1 if errors else 0)
