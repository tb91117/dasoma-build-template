"""Your measurement code.

For Build Zero this is already written: run the workflow and submit the run's link.
For later builds, the brief's Claude Code prompt adds the build's measurement here. Write only to the
--out file, as {"results": {"key": number or "not measured"}}. Never invent a number you didn't measure.
"""
import argparse
import json


def build_zero(data_path: str) -> dict:
    with open(data_path, encoding="utf-8", newline="") as f:
        text = f.read()
    return {"lines": len(text.splitlines()), "words": len(text.split()), "characters": len(text)}


MEASURES = {"build-zero": build_zero}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--build", required=True)
    ap.add_argument("--track", required=True)
    ap.add_argument("--data", default="")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    measure = MEASURES.get(args.build)
    if measure is None:
        raise SystemExit(f"No measurement for build '{args.build}' yet. Add it to measure.py (see the brief).")
    results = measure(args.data)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump({"results": results}, f, indent=2)
    print(f"Measured: {results}")


if __name__ == "__main__":
    main()
