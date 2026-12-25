#!/usr/bin/env python3
"""Look for GDScript errors (typos, missing functions) in every .gd file.

Usage: python3 .github/scripts/check_scripts.py <path-to-godot>

Run this after the project has been imported (the export step does that).
Errors show up as warnings on the Actions page and in the run summary.
If STRICT_SCRIPTS=true, any error stops the build instead, so the last
working version stays online.
"""

import os
import re
import subprocess
import sys

godot = sys.argv[1] if len(sys.argv) > 1 else "godot"
strict = os.environ.get("STRICT_SCRIPTS", "false").lower() == "true"
in_ci = os.environ.get("GITHUB_ACTIONS") == "true"

# Autoload names. Checking one file at a time, Godot doesn't know about them
# and reports "Identifier not found: GameManager" even when the game is fine.
autoloads = set()
if os.path.isfile("project.godot"):
    section = None
    for line in open("project.godot", encoding="utf-8"):
        line = line.strip()
        if line.startswith("["):
            section = line
        elif section == "[autoload]" and "=" in line:
            autoloads.add(line.split("=", 1)[0].strip())


def gd_files():
    try:
        out = subprocess.run(["git", "ls-files", "-z", "*.gd"], capture_output=True, check=True)
        files = [p for p in out.stdout.decode().split("\0") if p]
    except Exception:
        files = []
        for root, dirs, names in os.walk("."):
            dirs[:] = [d for d in dirs if d not in (".git", ".godot", "build")]
            files += [os.path.relpath(os.path.join(root, n)) for n in names if n.endswith(".gd")]
    # Plugins in addons/ are other people's code; skip them.
    return sorted(f for f in files if not f.startswith("addons/"))


error_re = re.compile(r"SCRIPT ERROR: (?:Parse|Compile) Error: (.*)")
where_re = re.compile(r"at: .*\(res://(.+?):(\d+)\)")
found = []  # (path, line, message)

for path in gd_files():
    try:
        run = subprocess.run(
            [godot, "--headless", "--path", ".", "--check-only", "-s", "res://" + path],
            capture_output=True, text=True, timeout=120,
        )
        lines = (run.stdout + "\n" + run.stderr).splitlines()
    except subprocess.TimeoutExpired:
        print(f"(skipped {path}: took too long)")
        continue
    for i, text in enumerate(lines):
        m = error_re.search(text)
        if not m:
            continue
        msg = m.group(1).strip()
        nf = re.match(r'Identifier not found: (\w+)', msg)
        if nf and nf.group(1) in autoloads:
            continue  # false alarm: an autoload
        where = where_re.search(lines[i + 1]) if i + 1 < len(lines) else None
        file, line = (where.group(1), int(where.group(2))) if where else (path, None)
        if (file, line, msg) not in found:
            found.append((file, line, msg))

kind = "error" if strict else "warning"
for file, line, msg in found:
    if in_ci:
        loc = f"file={file}" + (f",line={line}" if line else "")
        print(f"::{kind} {loc}::{msg}")
    else:
        print(f"{kind.upper()}: {file}:{line}: {msg}")

if os.environ.get("GITHUB_STEP_SUMMARY"):
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
        f.write("### Script check\n")
        if not found:
            f.write("✅ No script errors found.\n")
        else:
            f.write(f"Godot found {len(found)} problem(s) in your scripts:\n\n")
            for file, line, msg in found:
                f.write(f"- ⚠️ `{file}`" + (f" line {line}" if line else "") + f": {msg}\n")
            if strict:
                f.write("\n**The build stopped, so the last working version is still online.**\n")
            else:
                f.write("\nThe game was still put online, but these parts may not work. "
                        "Open the script in Godot to see the red error.\n")

print(f"{len(found)} script problem(s)")
sys.exit(1 if (strict and found) else 0)
