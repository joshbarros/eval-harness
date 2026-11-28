from __future__ import annotations

import json
from pathlib import Path

from evals.scorers import contains_all, exact_match


def load_jsonl(path: str | Path) -> list[dict]:
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]


def evaluate(cases: list[dict], predictions: list[dict], gate: float = 0.8) -> dict:
    preds = {p["id"]: p.get("output", "") for p in predictions}
    rows = []
    for c in cases:
        actual = preds.get(c["id"], "")
        checks: dict[str, bool] = {}
        if "expected" in c:
            checks["exact"] = exact_match(c["expected"], actual)
        if "must_include" in c:
            checks["keywords"] = contains_all(c["must_include"], actual)
        passed = bool(checks) and all(checks.values())
        rows.append({"id": c["id"], "passed": passed, "checks": checks})
    rate = sum(1 for r in rows if r["passed"]) / len(rows) if rows else 0.0
    return {"rows": rows, "rate": rate, "gate": gate, "ok": rate >= gate, "total": len(rows)}


def report(result: dict) -> str:
    lines = [f"{'CASE':<22}{'RESULT'}"]
    for r in result["rows"]:
        lines.append(f"{r['id']:<22}{'PASS' if r['passed'] else 'FAIL ' + str(r['checks'])}")
    status = "PASS" if result["ok"] else "FAIL"
    lines.append("")
    lines.append(f"score {sum(1 for r in result['rows'] if r['passed'])}/{result['total']} = {result['rate']:.0%} · gate {result['gate']:.0%} → {status}")
    return "\n".join(lines)
