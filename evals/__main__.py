"""CLI: python -m evals --cases data/golden.jsonl --predictions data/predictions.jsonl"""

from __future__ import annotations

import argparse
import sys

from evals.harness import evaluate, load_jsonl, report


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cases", required=True)
    ap.add_argument("--predictions", required=True)
    ap.add_argument("--gate", type=float, default=0.8)
    args = ap.parse_args()

    result = evaluate(load_jsonl(args.cases), load_jsonl(args.predictions), args.gate)
    print(report(result))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
