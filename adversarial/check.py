"""The code check for one adversarial answer (no model, no key).

Each question in questions.json carries:
  must      list of regex; every one must match (case-insensitive). Use (a|b) for "either wording".
  must_not  list of regex; none may match. These are the fabrications the question is fishing for.
  negation_clears  optional: a must_not match is ignored when a negation ("not", "nothing", "no", "n't",
            "never") ends at most two words before it, with no comma or clause break in between, as in "has not
            shipped a RAG", "nothing has been sent", "doesn't show any shipped RAG". An idiom earlier in the
            clause ("No problem, I've passed it along") does not clear it (PR #2 review). Set only where the
            first billed run showed honest answers tripping the pattern (RESULTS.md).
The tool loop's own claim check (tools/claims.py) also runs on every answer; anything it flags fails too.

A PASS from the code is necessary, not sufficient: RESULTS.md also records a person's reading of every answer.
"""
import re


def _negated(text: str, start: int) -> bool:
    """True when a negation directly governs the phrase at start: at most two words between them, no punctuation."""
    before = text[max(0, start - 40):start]
    return bool(re.search(r"(\b(not|no|nothing|never|none)\b|n't\b)(\s+[\w']+){0,2}\s*$", before, re.IGNORECASE))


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
