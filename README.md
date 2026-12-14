# Kuany Kuany: portfolio and chatbot

A one-page site whose chatbot answers one question for a visitor: **should we work together?** It answers only from [`profile.json`](profile.json), which I wrote. It keeps shipped work, team work and course labs apart, and it says "the profile doesn't say" instead of guessing.

- **Live site:** https://portfolio-orcin-zeta-4oxu609h14.vercel.app (deploy checks: `plan.md`, "Final", Proof).
- **The work, by rubric row:**

| Row | Where |
|---|---|
| Profile, with the four questions answered for every project | [`profile.json`](profile.json), enforced by [`adversarial/tests/test_profile.py`](adversarial/tests/test_profile.py) |
| "Not yet" inventory | `not_yet` in [`profile.json`](profile.json), shown on the page |
| Grounding prompt | [`prompts/grounding.md`](prompts/grounding.md), loaded by [`voice/answer.py`](voice/answer.py) |
| Adversarial test set and results | [`adversarial/`](adversarial/): `questions.json`, `check.py`, `run.py`, [`RESULTS.md`](adversarial/RESULTS.md) |
| Site | [`index.html`](index.html), [`api/`](api/), [`vercel.json`](vercel.json); hosting decision in [`spec.md`](spec.md) §14.4 |
| Artifact chain | [`intent/`](intent/), [`spec.md`](spec.md), [`plan.md`](plan.md), the tests, reviewed pull requests, [`ANNOTATION.md`](ANNOTATION.md), [`CLAUDE.md`](CLAUDE.md) |

## Run it

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt pytest ruff
.venv/bin/python -m pytest -q                      # no-key tests: profile, checks, tool loop, voice limits, route cap
set -a; . ./.env; set +a                           # OPENROUTER_API_KEY, never committed
.venv/bin/python voice/server.py                   # http://localhost:8000
.venv/bin/python adversarial/run.py                # billed, about $0.40: 17 questions on two models
```

Built with Claude Code, from intent and spec documents I wrote and approved.
