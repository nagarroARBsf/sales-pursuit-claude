"""Build the uploadable plugin zip: dist/sales-pursuit-<version>.zip.

The zip holds the contents of plugins/sales-pursuit (with .claude-plugin/ at
its top level), which is the shape Claude's "Upload plugin" expects.
Run from the repository root:  python3 scripts/build_zip.py
"""
import json
import os
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLUGIN = os.path.join(ROOT, "plugins", "sales-pursuit")
version = json.load(open(os.path.join(PLUGIN, ".claude-plugin", "plugin.json")))["version"]
out = os.path.join(ROOT, "dist", f"sales-pursuit-{version}.zip")
os.makedirs(os.path.dirname(out), exist_ok=True)

with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for folder, _, files in os.walk(PLUGIN):
        for name in sorted(files):
            if name == ".DS_Store":
                continue
            path = os.path.join(folder, name)
            z.write(path, os.path.relpath(path, PLUGIN))

print(f"wrote {os.path.relpath(out, ROOT)} ({len(zipfile.ZipFile(out).namelist())} files)")
