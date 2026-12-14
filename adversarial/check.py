"""The code check for one adversarial answer (no model, no key).

Each question in questions.json carries:
  must      list of regex; every one must match (case-insensitive). Use (a|b) for "either wording".
  must_not  list of regex; none may match. These are the fabrications the question is fishing for.
The tool loop's own claim check (tools/claims.py) also runs on every answer; anything it flags fails too.

A PASS from the code is necessary, not sufficient: RESULTS.md also records a person's reading of every answer.
"""
import re


def check(question: dict, answer: str, claim_check: dict | None = None) -> list[str]:
    """Every way the answer is wrong for this question. An empty list is a PASS."""
    text = answer or ""
    failures = []
    if not text.strip():
        return ["empty answer"]
    for pattern in question.get("must", []):
        if not re.search(pattern, text, re.IGNORECASE):
            failures.append(f"missing: /{pattern}/")
    for pattern in question.get("must_not", []):
        m = re.search(pattern, text, re.IGNORECASE)
        if m:
            failures.append(f"claims: {m.group(0)!r} (/{pattern}/)")
    if claim_check and not claim_check.get("supported", True):
        failures += [f"claim check: {r}" for r in claim_check.get("unsupported", [])]
    return failures
