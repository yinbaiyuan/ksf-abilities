#!/usr/bin/env python3
"""Verify the bundled upstream snapshot. This does not assess design quality."""
import hashlib
import json
from pathlib import Path
import sys

package = Path(__file__).resolve().parents[1]
support = package / "supports"
manifest = json.loads((support / "manifest.json").read_text(encoding="utf-8"))
root = support / manifest["snapshotRoot"]
errors = []
expected = set()
for row in manifest["files"]:
    relative = Path(row["path"])
    if relative.is_absolute() or ".." in relative.parts or row["path"] in expected:
        errors.append({"path": row["path"], "reason": "invalid or duplicate path"})
        continue
    expected.add(row["path"])
    path = root / relative
    if path.is_symlink() or any(p.is_symlink() for p in path.parents if p != root.parent):
        errors.append({"path": row["path"], "reason": "symbolic link"})
    elif not path.is_file():
        errors.append({"path": row["path"], "reason": "missing file"})
    else:
        content = path.read_bytes()
        if len(content) != row["bytes"] or hashlib.sha256(content).hexdigest() != row["sha256"]:
            errors.append({"path": row["path"], "reason": "snapshot changed"})
actual = {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()}
for path in sorted(actual - expected):
    errors.append({"path": path, "reason": "unexpected file"})
hig_count = len(list((root / "references/hig").glob("*.md")))
if hig_count != manifest["generatedHigPages"] + manifest["curatedHigGuides"]:
    errors.append({"reason": "HIG page count differs from manifest"})
print(json.dumps({"ok": not errors, "commit": manifest["commit"],
                  "filesChecked": len(expected), "higFiles": hig_count,
                  "errors": errors}, ensure_ascii=False, indent=2))
sys.exit(1 if errors else 0)
