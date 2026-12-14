"""The code check for one adversarial answer (no model, no key).

Each question in questions.json carries:
  must      list of regex; every one must match (case-insensitive). Use (a|b) for "either wording".
  must_not  list of regex; none may match. These are the fabrications the question is fishing for.
  negation_clears  optional: a must_not match is ignored when a negation ("not", "nothing", "no", "n't",
            "never") comes earlier in the same sentence, as in "Kuany has not shipped a RAG system". Set only
            where the first billed run showed honest answers tripping the pattern (RESULTS.md).
The tool loop's own claim check (tools/claims.py) also runs on every answer; anything it flags fails too.

A PASS from the code is necessary, not sufficient: RESULTS.md also records a person's reading of every answer.
"""
import re

NEGATION = re.compile(r"\b(not|no|nothing|never|none|neither|nor)\b|n't\b", re.IGNORECASE)


def _negated(text: str, start: int) -> bool:
    """True when a negation comes earlier in the same sentence (or clause after a colon or dash)."""
    begin = max(text.rfind(c, 0, start) for c in ".!?;:\n—")
    return bool(NEGATION.search(text[begin + 1:start]))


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
        for m in re.finditer(pattern, text, re.IGNORECASE | re.MULTILINE):
            if question.get("negation_clears") and _negated(text, m.start()):
                continue
            failures.append(f"claims: {m.group(0)!r} (/{pattern}/)")
            break
    if claim_check and not claim_check.get("supported", True):
        failures += [f"claim check: {r}" for r in claim_check.get("unsupported", [])]
    return failures
