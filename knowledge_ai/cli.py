from __future__ import annotations
import argparse
import json
from pathlib import Path
from .core import report

def main():
    parser = argparse.ArgumentParser(description="ABIPTOM Knowledge AI impact scanner")
    parser.add_argument("--changes", required=True, type=Path)
    parser.add_argument("--knowledge", required=True, type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not args.changes.is_file():
        parser.error("Changes file not found")
    try:
        result = report(args.changes.read_text(encoding="utf-8").splitlines(), args.knowledge)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    payload = json.dumps(result, indent=2, ensure_ascii=False)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload + "\n", encoding="utf-8")
    print(payload)

if __name__ == "__main__":
    main()
