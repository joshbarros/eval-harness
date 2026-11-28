# eval-harness

A small, reusable **LLM eval harness**: golden sets, multiple scorers, and a CI gate.

![license](https://img.shields.io/badge/license-MIT-blue)
![python](https://img.shields.io/badge/python-3.11%2B-blue)
![CI](https://github.com/joshbarros/eval-harness/actions/workflows/ci.yml/badge.svg)

## Why

A number nobody acts on is decoration. This harness turns model outputs into a **pass/fail gate** you can wire into CI: load a golden set, score predictions, and fail the build below a threshold.

## Usage

```bash
python -m evals --cases data/golden.jsonl --predictions data/predictions_good.jsonl
python -m evals --cases data/golden.jsonl --predictions data/predictions_bad.jsonl   # exits 1
```

## Scorers

- `exact_match(expected, actual)`
- `contains_all(keywords, actual)`
- `keyword_recall(keywords, actual)`

Add your own in `evals/scorers.py` and reference them in `golden.jsonl` via `expected` / `must_include`.

## Format

`golden.jsonl`:
```json
{"id": "case-1", "expected": "exact answer", "must_include": ["keyword", "another"]}
```

`predictions.jsonl`:
```json
{"id": "case-1", "output": "the model's answer"}
```

The exit code is the gate: `0` above threshold, `1` below. That is the whole point.
