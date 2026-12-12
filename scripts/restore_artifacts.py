"""Restore original binary assets locally; never overwrite existing mismatched files."""
import argparse
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "docs" / "artifact-manifest.json"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, help="Local downloaded AI Model folder")
    parser.add_argument("--check", action="store_true", help="Verify existing local assets without copying")
    parser.add_argument("--group", choices=["all", "static", "model"], default="all")
    args = parser.parse_args()
    if not args.check and args.source is None:
        parser.error("--source is required unless --check is used")
    entries = json.loads(MANIFEST.read_text(encoding="utf-8"))
    missing, conflicts, ready = [], [], 0
    for item in entries:
        if args.group != "all" and item["group"] != args.group:
            continue
        dest = ROOT / item["destination"]
        if dest.is_file():
            if dest.stat().st_size == item["size"]:
                ready += 1
            else:
                conflicts.append(item["destination"])
            continue
        if dest.exists():
            conflicts.append(item["destination"])
            continue
        if not args.check:
            source = args.source / item["source"]
            if source.is_file() and source.stat().st_size == item["size"]:
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, dest)
                ready += 1
                continue
        if item["required"]:
            missing.append(item["destination"])
    if not args.check:
        (ROOT / "plant_disease_detection" / "static" / "img").mkdir(parents=True, exist_ok=True)
    print(f"Ready: {ready}; required missing: {len(missing)}; conflicts: {len(conflicts)}")
    for name in missing:
        print("MISSING:", name)
    for name in conflicts:
        print("CONFLICT (left untouched):", name)
    return 1 if missing or conflicts else 0

if __name__ == "__main__":
    raise SystemExit(main())
