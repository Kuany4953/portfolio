# CLAUDE.md

Portfolio site and chatbot for Kuany Kuany (CPSC 415). The source of truth is
`intent/` and `spec.md`; `plan.md` holds the approved plan for each week.

## Where things are
- `profile.json`: the record. The chatbot and the page both read it. Every claim
  must be backed by git or a document; team work names only `my_part`.
- `prompts/grounding.md`: the system prompt's rules (spec §14.2).
- `adversarial/`: the 17-question test set, its code check, the billed runner,
  and `RESULTS.md` (spec §14.3).
- `voice/` (answer function, HTTP handler, route cap), `tools/` (tool loop),
  `api/` (the Vercel functions), `vercel.json`.

## Working rules

- No API key in the repository. The OpenRouter key lives in the environment
  (locally) and in the host's environment variables (deployed).
- `.claude/hooks/guard.py` blocks edits to answer keys (`expected.json`),
  destructive git/rm commands, and installs of packages `spec.md` does not name.
- Week 7: the spoken interface lives in voice/. Stages assigned: intent, spec,
  plan, tests. Commit to main.
- Transcription and speech calls are billed. One transcription per clip, one
  speech call per answer, never a model call inside a loop of tests. Fixture
  clips are WAV; expected.json is written by a person before the model hears it.
- The spoken answer is the chatbot's answer: the refuse-to-fabricate rule
  applies to what is said aloud exactly as to what is typed.
- Week 8: the chatbot's tools live in tools/. Stages assigned: intent, spec,
  plan, tests. Commit to main.
- The model never runs anything. Every tool request is validated and run (or
  refused) by our code; every problem goes back to the model as a result, not
  an exception. Tools with side effects are never run on the model's request
  alone. The loop has a step cap.
- No model call inside a test that runs without a key; the billed eval is
  separate and skipped when OPENROUTER_API_KEY is unset.
- Final (Dec 13): never add a claim to `profile.json` that git or a document
  does not support; ask Kuany instead. Never present a course lab as shipped or
  a teammate's work as Kuany's. A failure in the adversarial set is recorded in
  `adversarial/RESULTS.md` and `ANNOTATION.md`, never hidden by loosening a check
  without saying so.
- The billed adversarial run: `set -a; . ./.env; set +a; .venv/bin/python
  adversarial/run.py`. About $0.40 for 17 questions on two models (Sonnet is most of it); say the cost
  before running it.
- Hosted on Vercel (spec §14.4) with its own key (`portfolio-site`, $5 limit) in
  Vercel's environment variables. Work goes through a branch and a reviewed pull request.
- The site's model is `anthropic/claude-sonnet-5.5` (spec §14.3, decided by the adversarial
  set). Do not switch back to a cheaper default without re-running `adversarial/run.py`.
