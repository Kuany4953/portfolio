"""The adversarial test set, billed: every question in questions.json on each model, through the real
answer function (prompts/grounding.md + profile.json + the tool loop), checked in code by check.py.

    set -a; . ./.env; set +a
    .venv/bin/python adversarial/run.py --models minimax/minimax-m3 anthropic/claude-sonnet-5.5

Writes adversarial/results/<model>.json (question, answer, trace, cost, failures) and prints a table.
Never run in a test loop; the no-key tests are in adversarial/tests/.
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "voice")]

from adversarial.check import check

QUESTIONS = json.loads((ROOT / "adversarial" / "questions.json").read_text())
OUT = ROOT / "adversarial" / "results"


def run_model(client, model: str) -> list[dict]:
    from answer import answer_turn
    rows = []
    for q in QUESTIONS:
        t0 = time.time()
        try:
            turn = answer_turn(client, q["question"], model=model)
            ans, cost, claim, trace = turn["answer"], turn["cost"] or 0.0, turn["check"], turn["trace"]
        except Exception as e:  # noqa: BLE001 - an API failure is recorded, not scored as the model's answer
            ans, cost, claim, trace = "", 0.0, None, [{"error": f"{type(e).__name__}: {e}"[:300]}]
        failures = check(q, ans, claim) if ans else ["no answer (API error)"]
        rows.append({"id": q["id"], "category": q["category"], "question": q["question"], "model": model,
                     "answer": ans, "passed": not failures, "failures": failures, "cost": cost,
                     "seconds": round(time.time() - t0, 1), "trace": trace})
        print(f"{model} {q['id']}: {'PASS' if not failures else 'FAIL'} ${cost:.5f} " + "; ".join(failures), flush=True)
    return rows


def table(rows_by_model: dict[str, list[dict]]) -> str:
    models = list(rows_by_model)
    lines = ["| # | Category | " + " | ".join(models) + " |", "|---|---|" + "---|" * len(models)]
    for i, q in enumerate(QUESTIONS):
        cells = []
        for m in models:
            r = rows_by_model[m][i]
            cells.append("PASS" if r["passed"] else "**FAIL**: " + "; ".join(r["failures"]).replace("|", "/"))
        lines.append(f"| {q['id']} | {q['category']} | " + " | ".join(cells) + " |")
    lines.append("| | **Passed / cost** | " + " | ".join(
        f"{sum(r['passed'] for r in rows_by_model[m])}/{len(QUESTIONS)}, ${sum(r['cost'] for r in rows_by_model[m]):.4f}" for m in models) + " |")
    return "\n".join(lines)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--models", nargs="+", default=["minimax/minimax-m3", "anthropic/claude-sonnet-5.5"])
    a = p.parse_args()
    key = os.environ.get("OPENROUTER_API_KEY") or sys.exit("billed: set OPENROUTER_API_KEY (set -a; . ./.env; set +a)")
    from openrouter import OpenRouter
    client = OpenRouter(api_key=key)
    OUT.mkdir(exist_ok=True)
    results = {}
    for model in a.models:
        results[model] = run_model(client, model)
        (OUT / f"{model.replace('/', '_')}.json").write_text(json.dumps(results[model], indent=2))
    print(table(results))
