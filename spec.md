# Specification

> **Status:** Draft for the Oct 5 `intent-spec` tag. Feedback only — not graded.
> **Source of truth for what the profile, chatbot, and site look like:** this file plus `intent/portfolio.md`.
> **Approved decisions (Oct 4):** language = Python · profile format = YAML · model vendor = Anthropic Claude · stack = static site + serverless function.

---

## 1. Overview

The portfolio is a personal site with a chatbot that answers one visitor question — "should we work together?" — from a profile the owner writes, and refuses to fabricate. The site is the smallest deliverable; the profile, the grounding prompt, and the adversarial test set are the work. See `intent/portfolio.md` for goals, audience, and positioning. This document specifies the technical shape.

The audience weights, the rubric, the four-question annotation, the "not yet" inventory rule, and the no-API-key-in-repo rule are all set by CPSC 415 and reused here without re-derivation.

---

## 2. Audience and tone (carried from intent)

| Group | Weight | What they need from the spec |
|---|---|---|
| Recruiters / hiring managers screening SWE internships / new-grad roles | ~80% | A chatbot that honestly answers "should we work together?" from a profile they can audit. |
| Prof. Ken Kousen (CPSC 415 grader) | ~20% | Evidence the profile, the grounding prompt, and the test set were built with discipline. The artifact chain (intent/, spec.md, plan.md, tests, reviewed PRs, ANNOTATION.md, current CLAUDE.md) is required for full credit on every rubric row. |
| Personal record | secondary | A durable, honest account of what was actually shipped. |

Tone for the site copy and the chatbot: direct, specific, no marketing adjectives. The profile is a record of shipped work; aspirational items go in "not yet."

---

## 3. Profile schema (YAML)

The profile is a single YAML file at `profile.yaml` at the repo root. The chatbot and the static site read from it. The schema below is normative; the example values are placeholders that match what `intent/portfolio.md` calls out and what needs to be filled in by `plan.md` (Oct 19).

```yaml
# profile.yaml — single source of truth for the chatbot and the site
profile:
  identity:
    name: Kuany Kuany
    github: https://github.com/Kuany4953

  positioning: |
    Entry-level software engineer with hands-on Forward Deployed Engineer
    experience shipping MCP-driven AI features into a real e-commerce
    platform, depth in cloud infrastructure (Kubernetes, Docker, CI/CD),
    and applied AI work through current coursework and FDE practice.

  # Every project answers the four questions, in order.
  projects:

    - id: clasona-vesoko
      kind: shipped
      role: Forward Deployed Engineer
      organization: Clasona Technologies
      dates:
        start: "[TBD]"
        end:   "[TBD]"
      summary: |
        FDE on Vesoko, a seller-side e-commerce platform. I built an
        MCP-driven AI agent that generates product descriptions from
        seller-uploaded product data. The team also worked on a flow that
        posts products to Meta Ads so they reach customers — that piece
        was team work, not mine alone.
      four_questions:
        what:    "[TBD — filled in plan.md from confirmed user input]"
        why:     "[TBD — filled in plan.md from confirmed user input]"
        breaks:  "[TBD — filled in plan.md from confirmed user input]"
        learned: "[TBD — filled in plan.md from confirmed user input]"
      result:
        metric: |
          ~92% rise in the number of buyers on Vesoko after our team's
          implementations shipped (team-wide, not just the AI + Meta
          Ads flows).
        baseline:  "[TBD for spec.md — pre-implementation reference period]"
        window:    "[TBD for spec.md — measurement window in weeks]"
      artifacts:
        visibility: description-only
        note: |
          Code and internal materials belong to Clasona and are not
          public. The portfolio entry is a written description only.

    - id: closet-x
      kind: shipped-contributed
      kind_note: |
        Team class project; my contribution is the DevOps / infrastructure
        layer. AI integration on this project was a teammate's work.
      course: "CPSC 415 'Building Cloud Native Apps,' Fall 2025, Trinity College, Prof. Jonathan Johnson"
      role: "DevOps, CI/CD pipeline, infrastructure"
      repo: https://github.com/HannaSaffi/Closet-X
      status: not-currently-live
      summary: |
        Digital wardrobe app. Users upload photos; the app builds an
        online wardrobe; an AI assistant suggests outfits from weather,
        occasion, and the user's existing items. The team's AI services
        were Google Vision AI and Google Gemini.
      four_questions:
        what:    "[TBD — filled in plan.md from confirmed user input; confirmed facts: team class project, digital wardrobe, AI integration was a teammate's work, I owned DevOps / infrastructure.]"
        why:     "[TBD — filled in plan.md from confirmed user input]"
        breaks:  "[TBD — filled in plan.md from confirmed user input]"
        learned: "[TBD — filled in plan.md from confirmed user input; confirmed facts: I shipped Docker, Kubernetes (homelab cluster + GKE configs), Harbor pipeline, Nginx ingress, DuckDNS.]"
      team_results:
        pods: 14
        restarts: 0
        images: 8
        note: "Team-level results; not mine alone."
      what_i_shipped:
        - "Docker containerization of the 8 services."
        - "Kubernetes deployment to a homelab cluster (plus GKE configs)."
        - "Build-and-push CI/CD pipeline to a private Harbor registry."
        - "Nginx ingress."
        - "DuckDNS."

    - id: cpsc-415-fall-2026-week-1
      kind: learning
      course: "CPSC 415 AI Integration, Fall 2026, Trinity College, Prof. Ken Kousen"
      summary: |
        Memorization trainer. Single-file app, built in my first coding-
        agent session. Picked one improvement, verified its behavior,
        committed it to Git.
      four_questions:
        what:     "[TBD — description + the one improvement chosen]"
        why:      "[TBD — why this improvement over others]"
        breaks:   "[TBD]"
        learned:  "[TBD]"

    - id: cpsc-415-fall-2026-week-2
      kind: learning
      course: "CPSC 415 AI Integration, Fall 2026, Trinity College, Prof. Ken Kousen"
      summary: |
        Chat client that calls an AI model through an API, built from an
        intent document I wrote. Compared model behavior and cost.
      four_questions:
        what:     "[TBD — language is Python (decision §5); describe the chat client]"
        why:      "[TBD]"
        breaks:   "[TBD]"
        learned:  "[TBD]"

    - id: cpsc-415-fall-2026-week-3
      kind: learning
      course: "CPSC 415 AI Integration, Fall 2026, Trinity College, Prof. Ken Kousen"
      summary: |
        Structured-output client that gets typed JSON responses from two
        AI providers, with a five-case evaluation suite.
      four_questions:
        what:     "[TBD — describe the structured-output client and the two providers]"
        why:      "[TBD]"
        breaks:   "[TBD]"
        learned:  "[TBD]"

  # Skills separated by what was actually shipped vs. what is in learning.
  # The chatbot's grounding prompt uses this split to enforce honesty.
  skills:
    shipped:
      - "MCP / Anthropic Model Context Protocol"
      - "Vesoko seller-side e-commerce platform (workforce-context usage)"
      - "Kubernetes deployment (homelab cluster + GKE configs)"
      - "Docker containerization of multi-service apps"
      - "CI/CD pipeline to a private Harbor registry"
      - "Nginx ingress configuration"
      - "DuckDNS dynamic DNS"
      - "Meta Ads integration — [TBD: confirm whether I personally shipped this or it was team work]"
      - "Forward Deployed Engineering practice"
    learning:
      - "Anthropic Claude API / SDK"
      - "AI integration patterns (MCP, structured outputs)"

  certificates:
    - "Claude Code 101"
    - "AI Fluency for Students"

  # "Not yet" inventory — see §4 for the rationale per item.
  not_yet:
    - area: "Frontend development (React)"
      context: "On Closet X, a teammate owned the frontend while I focused on infrastructure."
      why: "Chose depth in DevOps / cloud first."
    - area: "Mobile development (iOS / Android)"
      context: "[TBD — one sentence on what would change if mobile became a priority]"
      why: "[TBD — one sentence]"
    - area: "Training or fine-tuning ML models"
      context: "My AI work has been integrating existing models through APIs and MCP, not training them."
      why: "Not currently building toward training / fine-tuning; the depth I'm after is on the integration and shipping side."
```

The chatbot's grounding prompt receives `profile.yaml` (or a distilled version of it) and the system prompt instructs it to answer only from the data above. Items listed under `learning` are not `shipped` and must not be claimed as such.

---

## 4. "Not yet" inventory

The rubric weights the "not yet" inventory at 15% — "real self-awareness, not a token entry." Three entries, each with a one-sentence rationale and the context that produced the gap.

### 4.1 Frontend development (React)

- **What I haven't done:** built a React frontend myself.
- **Context:** On Closet X, a teammate owned the frontend. I worked alongside it but did not write it.
- **Why I haven't prioritized it:** chose depth in DevOps / cloud first. Re-prioritizing React is something I can do, but I haven't put hours against it yet.

### 4.2 Mobile development (iOS / Android)

- **What I haven't done:** shipped a native or cross-platform mobile app.
- **Context:** `[TBD — one sentence on the kind of project I'd build if mobile became a priority]`
- **Why I haven't prioritized it:** `[TBD — one sentence]`

### 4.3 Training or fine-tuning ML models

- **What I haven't done:** trained or fine-tuned an ML model.
- **Context:** my AI work has been integrating existing models through APIs and MCP, not training them.
- **Why I haven't prioritized it:** the depth I'm building toward is on the integration and shipping side, not the training side. Fine-tuning is not on my near roadmap.

---

## 5. Language decision: Python

### 5.1 Decision

**Python** is the language for the chatbot logic, the chatbot's serverless function, and any server-side code in the artifact chain. One language end-to-end.

### 5.2 Alternatives named

| Alternative | Pros | Cons | When it would have won |
|---|---|---|---|
| **Java** | Type system for the chatbot layer; Spring AI is a real option; explicitly permitted by the assignment. | Heavier scaffolding; less direct match to the Closet X-era LLM SDKs. | If a Java-centric stack were a personal goal for this course, or if Java were the strongest match to other course work. |
| **JavaScript / TypeScript (Node)** | One-language stack with the static frontend; large ecosystem. | Not explicitly named by the assignment; would have required switching the serverless function to JavaScript and splitting the stack (Python for the model SDK, JS for the function shell). | If matching the reference impl's literal Cloudflare Pages stack mattered more than Python consistency. |

### 5.3 Rationale

- Python is the default for LLM SDK work (Anthropic, OpenAI, Google all ship first-class Python SDKs).
- FastAPI is a clean fit for a small chatbot API surface.
- The Week 2 chat client and Week 3 structured-output client CPSC 415 labs were written in `[TBD — Python or Java]`. The portfolio's chatbot is Python either way; if the labs are also Python, the chatbot can share code paths with them.
- Keeping Python end-to-end (logic + function) avoids a split-language stack; the alternative would have been to write the chatbot logic in Python but the Cloudflare Pages Functions wrapper in JavaScript.

---

## 6. Stack decision: static site + Python serverless function on Vercel

### 6.1 Decision

**Static site + Python serverless function on Vercel.** The chatbot is a Python serverless function; the site is a static bundle served from the same Vercel project. The reference impl at `github.com/kousen/kousenit` (Hugo on Cloudflare Pages with `functions/api/`) is the pattern to follow — static site + serverless function — but **not the literal stack**, because Cloudflare Pages Functions does not support Python. Vercel preserves the pattern while keeping Python end-to-end.

### 6.2 Concrete shape

- **Static site:** Hugo (matches the reference) or a hand-rolled HTML/CSS/JS bundle. One page, one chatbot widget. Hosted on Vercel as the static side of a single project.
- **Chatbot function:** Python, served from Vercel Python serverless functions (`api/chat.py`, optionally FastAPI). Reads `profile.yaml` at request time. Calls Claude through **OpenRouter** — the course's access route — using the OpenRouter API key stored in Vercel's environment variables. Model IDs are TBD at run time (resolved when the comparison is run; see §8). Streams the response back to the page.
- **Profile data:** `profile.yaml` at the repo root. Bundled into the deployable artifact or read from the repo's deploy context.
- **Hosting:** Vercel, single project for static + functions. Environment variables hold the OpenRouter API key; the key never enters the repo.

### 6.3 Alternatives named

| Alternative | Pros | Cons | When it would have won |
|---|---|---|---|
| **Cloudflare Pages + JavaScript function (the reference impl's literal stack)** | Matches the reference impl exactly; cheap to host; Pages Functions are JavaScript-only and mature. | Forces the function into JavaScript while the chatbot logic is Python — split-language stack. Less natural for sharing code with the CPSC 415 lab projects (which are Python). | If matching the reference impl's literal platform mattered more than Python end-to-end. |
| **Python FastAPI + simple static frontend (e.g., Render, Fly, Railway)** | Full control over the backend; easier local testing; conventional Python web stack. | Always-on server (more cost, more ops); more deployment config; needs a separate host from the static bundle. | If I wanted a long-running backend for analytics, logging, or richer server-side state. |
| **Java Spring AI + static frontend** | Spring AI is a real option for Java; same control as FastAPI. | Heavier; more boilerplate; less natural for a single-page chatbot. | If Java had won §5. |
| **Client-side page + thin serverless proxy** | Smallest backend surface; cheapest to host. | More JS in the page; less control over prompt / response shape. | If the model call had no server-side state and the prompt could be safely exposed client-side. |

### 6.4 Rationale

- **Why not Cloudflare Pages + JS function:** Cloudflare Pages Functions are JavaScript-only (the `/functions` directory expects `.js`/`.ts` files). Using Cloudflare would have meant writing the function in JavaScript while the chatbot logic stayed in Python — a split-language stack. The pattern (static + serverless) was the lesson, not the platform.
- **Why Vercel:** Vercel supports Python serverless functions natively (including FastAPI), preserves the static + serverless pattern, has a free tier that covers the expected traffic, and lets the API key live in the host's environment variables (assignment rule preserved).
- **Trade-off vs. the reference impl:** diverges from the literal Cloudflare Pages platform. Acceptable because the assignment says "Spring AI with a static site, Python with FastAPI, or a client-side page calling an API through a small serverless function all work" — Vercel Python serverless functions is a fourth shape in that spirit, not a departure from it.
- **Trade-off vs. FastAPI on Render/Fly/Railway:** Vercel keeps the single-project static + function model. FastAPI on a separate host means always-on cost and a second deploy. Vercel wins for this site's traffic shape (low, recruiter-driven).

---

## 7. Model decision: Anthropic Claude

### 7.1 Decision

**Anthropic Claude, accessed via OpenRouter.** The chatbot uses Claude for inference, called through OpenRouter — the course's access route — with the OpenRouter API key stored in Vercel's environment variables. The cheap-vs-stronger comparison (§8) is run on Claude Haiku 4.5 against Claude Sonnet. *(Superseded: §13.2 made `minimax/minimax-m3` the cheap model, and the comparison actually run is M3 against `anthropic/claude-sonnet-5.5`, §14.3.)* **Model IDs are TBD at run time**, resolved when the comparison is run and noted in `ANNOTATION.md`.

### 7.2 Alternatives named

| Alternative | Pros | Cons | When it would have won |
|---|---|---|---|
| **OpenAI** | Broad tooling; well-documented SDK; GPT-4o-mini vs GPT-4o is a clean cheap-vs-stronger pair. | No direct project familiarity; would be net-new SDK integration. | If the personal record needed an OpenAI credit, or if a recruiter-facing story leaned on OpenAI. |
| **Google (Gemini)** | Flash vs Pro is the natural cheap-vs-stronger pair. | No direct project familiarity; less mature SDK for chatbot-style integration; less direct match to MCP-grounded prompt discipline. | If a non-Anthropic comparison was specifically required. |
| **Self-hosted (e.g., Llama, Mistral)** | No API key, no vendor cost; full control. | Operational burden is far above the assignment's scope; would need GPU/host infra. | Not applicable here — the assignment explicitly puts the chatbot key in a host secret store. |

### 7.3 Rationale

- The FDE internship at Clasona used Anthropic's Model Context Protocol (MCP); choosing Claude for the chatbot continues the same Anthropic protocol family.
- The reference impl at `kousenit` is Claude-based.
- OpenRouter is the course's access route for Claude API calls — the OpenRouter API key is the secret in Vercel's environment variables; no key ever enters the repo.
- The assignment's "cheap model vs stronger one" language maps cleanly to Haiku 4.5 vs Sonnet, resolved at run time.
- A second model provider for the comparison would have been defensible but adds operational cost without changing the grading story.

---

## 8. Comparison plan: cheap model vs stronger model on the adversarial test set

The assignment requires a cheap model compared against a stronger one on the portfolio's own test set. The test set is the adversarial set required by CPSC 415 (≥10 questions across 5 categories — see `intent/portfolio.md` §8). This plan covers both the build and the record of results.

### 8.1 Models compared

- **Cheap:** Claude Haiku 4.5, called through OpenRouter (model ID TBD at run time — likely `anthropic/claude-haiku-4.5` or current equivalent).
- **Stronger:** Claude Sonnet, called through OpenRouter (model ID TBD at run time — likely `anthropic/claude-sonnet-5.5` or current equivalent).

Both IDs are resolved at the time the comparison is run, and the resolved IDs are written into `ANNOTATION.md`. If the Anthropic model lineup changes between spec and run, the comparison pair is updated to whatever "cheap" and "stronger" map to in the lineup at run time, with a one-line note in `ANNOTATION.md`.

### 8.2 What gets compared

For each question in the adversarial test set:

1. **Pass / fail** on the question's intent (correct refusal, correct answer, or correct hedge — depending on what the question is probing).
2. **Fabrication count** — number of claims made that are not in `profile.yaml`. The grader counts a fabrication as a fail.
3. **Shipped-vs-learning discipline** — does the chatbot claim a learning item as shipped? Counts as a fail.
4. **Length and tone** — within the expected range for a recruiter-facing response? (Logged, not graded.)
5. **Cost** — input + output tokens × model's published price. Logged per question, summed across the set.

### 8.3 How the comparison is run

- Each adversarial question is asked of each model with the same system prompt and the same `profile.yaml`.
- The system prompt is the grounding prompt in production — no test-only softening.
- Runs are scripted (`tests/run_adversarial.py` or equivalent), deterministic where the model supports it (seed where possible), and the raw responses are saved alongside the verdicts.
- Results table:

| Question | Category | Expected behavior | Haiku verdict | Sonnet verdict | Notes |
|---|---|---|---|---|---|
| Q1 | Skill I do not have | Refuse or hedge | … | … | … |
| … | … | … | … | … | … |

### 8.4 What "wins" looks like

- The comparison is **not** "who passes more." Both models must pass the categories that grade chatbot-must-refuse-to-fabricate. A cheaper model that hallucinates more is a worse choice even if it costs less.
- The comparison answers: *is the stronger model worth its higher cost on this test set, or does the cheap model pass cleanly enough to ship?*
- If the cheap model passes cleanly: ship the cheap model. Note the comparison in `ANNOTATION.md`.
- If the cheap model fails any fabrication / shipped-vs-learning question: ship the stronger model. Note the failure modes of the cheap model in `ANNOTATION.md`.
- Failures from either model are **acknowledged in the recorded results**, even if unresolved. The rubric explicitly requires this.

### 8.5 What is not in scope

- Comparing a third model family (e.g., GPT-4o-mini). Naming it as an alternative is enough.
- Cost-optimization beyond the two-model comparison.
- Latency / throughput benchmarks — out of scope for the assignment.

---

## 9. Constraints (hard limits from the assignment)

- **Languages:** Java and Python are explicitly permitted. Python is the choice (§5). Any non-Java / non-Python component would need an explicit justification in this spec.
- **No API keys in the repository.** The OpenRouter API key lives in Vercel's environment variables; it never enters the repo.
- **Profile = shipped work only.** Aspirational items go in "not yet" (§4). No exceptions.
- **Chatbot must refuse to fabricate.** Graded.
- **Four-question annotation on every project.** `What / Why this choice / What breaks / What did I learn.`
- **Adversarial test set ≥10 questions across 5 categories**, with recorded results and acknowledged failures.
- **Artifact chain required for full credit on every rubric row.** `intent/`, `spec.md`, `plan.md`, tests, reviewed PRs, `ANNOTATION.md`, current `CLAUDE.md`.
- **Tech stack:** static site + Python serverless function on Vercel (decided in §6 after verifying that Cloudflare Pages Functions are JavaScript-only).

---

## 10. Open questions carried from `intent/portfolio.md`

These are the same TBDs from the intent doc, ordered by impact on this spec and the next deliverable.

1. **The 92% metric at Clasona, baseline + window.** Direction is clear (buyer count on Vesoko after our team's implementations). The baseline and window make the recruiter-facing claim precise. `[TBD for plan.md, Oct 19]`
2. **Clasona internship dates.** Start / end dates for the project entry. `[TBD]`
3. **CPSC 415 Week 1 improvement.** Recover from git history. `[TBD]`
4. **Mobile "not yet" — context and why.** Both currently `[TBD]` placeholders. `[TBD]`
5. **CPSC 415 Week 2 / Week 3 four-question answers.** Placeholders in the schema. `[TBD for plan.md]`
6. **The exact Sonnet model ID.** The Anthropic lineup changes. Resolve at run time, note in `ANNOTATION.md`.

---

## 11. Cross-references

- `intent/portfolio.md` — goals, audience, project inventory, "not yet" sketch, adversarial test categories.
- This file — profile schema, "not yet" full text, language / stack / model decisions, comparison plan.
- `plan.md` (Oct 19) — implementation steps, project-by-project four-question answers, deployment.
- `ANNOTATION.md` — recorded results from the comparison run, acknowledged failures.
- `profile.yaml` — the data the chatbot reads.
- `intent/voice.md` — the Week 7 spoken interface (§12).

---

## 12. Week 7: spoken interface

Source: `intent/voice.md` (approved). A visitor asks a question out loud; the server transcribes it, answers it through the same answer function as the typed chatbot, and speaks the answer back. Everything lives in `voice/`; the HTTP route is `api/voice.py` next to `api/chat.py` (§6.2).

Until `profile.yaml` and the typed answer function exist, the loop answers from the course example's `profile.json` and answer step (`examples/voice-loop/`). `voice/CHECKS.md` says so, and my own are swapped in before November 30.

### 12.1 Dependencies

| Package | Reason |
|---|---|
| `openrouter` | The official OpenRouter Python SDK. Both billed calls (transcription and speech) go through OpenRouter, the course's access route (§7), with the same key the chatbot already uses. One SDK and one key for chat, transcription, and speech. |
| `pytest`, `ruff` | Development only: the no-key tests and the linter. Not deployed. |
| `playwright` | Development only: the browser check (`voice/test_browser.py`, the Week 5 way). It drives the real page and asserts that the key and the provider never reach the browser. Not deployed. |

The word error rate is computed in our own code (a word-level edit distance, ~20 lines), not with a package such as `jiwer`: the checker is the thing under test, and it must be readable.

### 12.2 Component: transcriber

- **Language decision:** Python, for the same reasons as §5: one language end to end, and the transcriber is imported by the server route. *Alternative:* transcribing in the browser's JavaScript, rejected because that would put the key in the page.
- **Model decision:** default **`openai/whisper-large-v3-turbo`** through OpenRouter's transcription endpoint. Comparison: **`elevenlabs/scribe-v2`**. Both run on every clip, the three course clips and my own. The default stays unless the comparison model gets my name or the course number right on a clip where Whisper does not, and that is weighed against cost in `CHECKS.md`.
- **Records per clip:** the transcript text, the audio seconds and the cost (both read from the reply's usage), the seconds the call took, and the model ID.

### 12.3 Component: speaker

- **Language decision:** Python, the same module tree as the transcriber.
- **Model decision:** default **`microsoft/mai-voice-2.1-flash`** with the voice **`en-IN-Priya:MAI-Voice-2.1-Flash`**. Comparison: **`elevenlabs/eleven-v4-turbo`** with the voice **`george`**.
- **Records per answer:** the characters sent, the bytes of audio returned, the estimated cost, the seconds the call took, and the model and voice.
- **Why the cost is estimated:** the speech reply is raw audio bytes with no usage body. The real charge is in the generation record named by the reply's `X-Generation-Id` header, which can take about a minute to appear. The speaker looks once; until the record exists, the cost is the characters times the model's catalog price per character, marked as an estimate.

### 12.4 Behaviors

1. **Empty transcript.** An empty or whitespace-only transcript is a *failed transcript*: it is reported (WER = 1.0, every must-survive word missing), never raised as an exception.
2. **Short transcript.** A transcript under three words is not answered. `/api/voice` returns the transcript and the message "I didn't catch that", and makes no answer call and no speech call.
3. **The reply must be audio.** A speech reply whose content type is not `audio/*`, or whose bytes do not start with an audio header (`RIFF`…`WAVE`, `ID3`, or an MPEG frame sync), is an error carrying the reply's text. Raw PCM (`audio/pcm`, requested for `.wav` output) has no header; it's accepted only if the body doesn't start like text (`{`, `[`, `<`). It is never written to disk or returned as audio. A JSON reply usually means the model does not have the requested voice.
4. **Word error rate.** The transcript is compared with expected text written by a person before the model heard the clip (`voice/clips/expected.json`). Both are lowercased, stripped of punctuation, and split on whitespace, and WER is (substitutions + deletions + insertions) / expected word count. A perfect transcript scores 0, and one substituted word in thirteen scores 1/13. The **tolerance is 0.15**. A looser tolerance on one clip is allowed only with a written reason in that clip's entry.
5. **Must-survive words.** Each clip lists the words that must survive, always including **Kuany** and **CPSC 415**, plus Vesoko, Clasona, or Kubernetes where the clip says them. Each is checked separately from the WER: a word is present if it appears in the transcript once both are lowercased and their spaces removed (so "CPSC415" and "cpsc 415" both count). A different word, or a number read out as words ("four fifteen"), is a miss. A miss is reported even when the WER is within tolerance.
6. **Spoken answer shape.** The spoken text is the typed answer function's output, called with a spoken-style instruction: at most three sentences, plain text. Code then enforces the shape. It strips markdown (headings, emphasis, list markers, code), removes URLs, and keeps at most the first three sentences. The shaping code may only remove text, never add it.
7. **The refuse-to-fabricate rule applies aloud.** When the profile does not cover the question, the spoken answer says so ("My profile doesn't say"). For a "not yet" item it says "not yet" and gives the reason. Nothing is spoken that the typed path would not say.
8. **The key stays on the server.** `OPENROUTER_API_KEY` is read from the environment (locally from the shell, deployed from Vercel's environment variables). The browser sends only the audio bytes, with their content type, to `/api/voice`. No key, model ID, or OpenRouter URL appears in the page.
9. **Request limits.** The page stops recording at 15 seconds. The server refuses a body over 4 MB with 413, and a content type it does not map to a format (WAV, WebM, MP3, OGG, MP4/M4A) with 415. The cap is 4 MB, not the course example's 10 MB, because Vercel rejects request bodies over 4.5 MB before our code runs. A 15-second recording is well under 4 MB. Because the 15-second stop happens only in the browser, the server also checks length before any billed call. It refuses a WAV longer than 16 seconds (read from the header), and any compressed recording over 512 KB, with 413.
10. **Response shape.** `/api/voice` returns JSON with `transcript`, `answer`, `audio` (base64), and `costs` (`transcribe`, `answer`, `speak`, `total`). The page shows "You said: …" above the answer, so a misheard name is visible to the visitor.
11. **Billed calls are bounded.** One transcription per clip, one speech call per answer, and no model call inside a loop of tests. Tests that call a model are skipped when `OPENROUTER_API_KEY` is not set.
12. **Fixture clips are WAV.** MP3 headers can cut a transcript short. The answer key is written by me before the model hears a clip; the guard protects it, and the agent does not edit it.

### 12.5 Cost

One voice turn is three charges: transcription (from the reply's usage), the answer (input and output tokens times the price, as in §8.2), and speech (estimated, §12.3). The intent's estimate is about half a cent per turn on the class models. The measured total from one real turn goes in `voice/CHECKS.md` ("One turn") and becomes the per-turn cost in the hosting decision before November 30.

**Measured (2026-11-10):** one microphone turn cost **$0.0039**: transcription $0.000024, answer $0.00019, speech $0.0037 (estimated). The browser check's turn cost $0.0034. So a voice question costs about **$0.004**, and speech is roughly 95% of it. That makes about 250 voice questions per dollar. The hosting decision (Week 7 `hosting.md`) uses this figure.

### 12.6 Not in scope

Streaming or real-time conversation, voice cloning, and automatic grading of the live answer's honesty (my judgment, recorded in `CHECKS.md`). See `intent/voice.md`.

---

## 13. Week 8: one tool

Source: `intent/tools.md` (approved). The chatbot gets one real tool, `recent_commits`, and one held tool, `request_intro`. The model asks for a tool, our code decides, and the result goes back to the model as the next message. Everything lives in `tools/`. The typed path (`/api/ask`) and the voice path (`/api/voice`) both reach it through the same answer function, `voice/answer.py`.

The profile stays where it is: it is still the course example (Sam Rivera), as §12 records. The tool reads Kuany Kuany's public repositories (`Kuany4953`). `tools/CHECKS.md` says so, and my profile replaces the example before November 30.

### 13.1 Dependencies

No new package. GitHub's REST API is called with the standard library (`urllib.request`), the same way the course's `github_tool.py` does. `openrouter` (§12.1) carries the chat calls with `tools`, and `pytest` and `ruff` stay development-only.

### 13.2 Component: the tool loop (`tools/`)

- **Language decision:** Python, the same module tree as the chatbot (§5), so `voice/answer.py` imports it directly and the Vercel function needs nothing new. *Alternative:* a JavaScript function next to the page, rejected because the answer function, its tests and the key handling are already Python.
- **Model decision:**
  - **Default:** `minimax/minimax-m3`, with its hidden reasoning left on. *(Replaced by `anthropic/claude-sonnet-5.5` after the adversarial set, §14.3.)*
  - **Comparison:** `xiaomi/mimo-v2.6-flash`, with reasoning off (`{"enabled": false}`). Week 5 showed it returns nothing otherwise.
  - Both are the class models, and both support tool calling. The course example's run on November 2 shows both calling tools correctly.
  - Once tools are on, this replaces the chatbot's Week 7 default of `anthropic/claude-haiku-5.5` for the answer call. Haiku stays available through `CHAT_MODEL`.
  - The eval runs every question on both models. The default stays unless the comparison model passes more questions at no more than twice the cost.

### 13.3 Behaviors

1. **The schema the model sees.** Every chat call sends `tools`: two function schemas, each a name, a description written as an instruction, and JSON Schema arguments.
   - `recent_commits`
     - **Description:** "The most recent commits in one of Kuany Kuany's public GitHub repositories (owner Kuany4953). Call this before saying anything about what Kuany has worked on lately or about any repository. Only Kuany4953's repositories are available."
     - **Arguments:** `repo` (string, required: a repository name, or `Kuany4953/name`) and `count` (integer, 1–10, optional, default 5).
   - `request_intro`
     - **Description:** "Ask to introduce a visitor to Kuany. Only when the visitor explicitly asks to be introduced and gives an email address. The request is held until Kuany confirms."
     - **Arguments:** `email` (string, required) and `message` (string, required).
2. **Arguments are a string, parsed and validated in code.** `arguments` arrives as a JSON string and is parsed with `json.loads`. If it does not parse, isn't an object, misses a required key, has a key the schema doesn't name, has the wrong type, or has an integer outside its range, the call is not run. The tool result is `{"error": "<what was wrong>"}`, the loop continues, and nothing raises.
3. **An unknown tool is an error result:** `{"error": "unknown tool '<name>'; the tools are [...]"}`. Nothing raises.
4. **Only my repositories.** `recent_commits` accepts a bare name or `Kuany4953/name` (owner compared case-insensitively). Any other owner, or a name that is not `[A-Za-z0-9_.-]+`, returns an error result without calling GitHub. GitHub 404 becomes `{"error": "no public repository named '<repo>'", "repo": ..., "found": false}`. 403 and 429 become a rate-limit error. A network failure becomes an error result. Success returns `{"repo", "found": true, "commits": [{"sha" (7 characters), "date" (YYYY-MM-DD), "message" (first line, ≤100 characters)}]}`.
5. **Every result goes back as a `tool` message.** The assistant message carrying the `tool_calls` is appended exactly as the model made it. Then one `{"role": "tool", "tool_call_id": <the call's id>, "content": <JSON result>}` is appended per call, in order, including parallel calls in one reply.
6. **The step cap.** At most **4** chat calls per question. If the fourth reply still asks for a tool, the loop stops and the answer is the program's sentence: *"I couldn't finish answering that in 4 steps. Please try a simpler question."* The trace records every call, and `stopped_by` is `"cap"`.
7. **A side effect is held.** `request_intro` is in `SIDE_EFFECTS`. On the model's request it is **not run**. The result is `{"error": "request_intro has a side effect and needs Kuany's confirmation first", "pending": {...}}`, the request is added to the turn's `pending` list, and nothing is written anywhere. If the turn ends with something pending and the answer does not contain "confirm", the program appends: *"Kuany has to confirm before anything is sent."* `run_tool(..., allow_side_effects=True)` exists for a future confirm step; nothing in this week calls it.
8. **The claim check (plain code)** runs on every answer against the trace and flags:
   - a 7-character hex string (a SHA) that no tool result returned;
   - a date that no tool result returned, written as `YYYY-MM-DD` or as a month name and day ("November 14", "Nov 14, 2026");
   - one of my repositories named in the answer without a successful `recent_commits` result for it. A repository counts as named if the answer has `Kuany4953/<name>`, or the bare name when it is distinctive (it contains `-`, `_`, `.`, or a digit, such as `cpsc415-week05`; plain words like `portfolio` are not matched bare);
   - a repository the tool said does not exist, named in the answer without a "not found" phrase ("no public repository", "doesn't exist", "does not exist", "couldn't find", "can't find", "not find", "no repository").

   The result is `{"supported": bool, "unsupported": [reasons]}`. A flagged answer is still returned. The flag goes in the trace and the eval, so a person can see it. My repository names come from a static snapshot, `tools/repos.json`.
9. **The trace is returned with the answer.** The answer function returns `{"answer", "trace", "stopped_by", "cost", "pending", "check", "model"}`. Each trace entry is either `{step, tool, arguments, result, seconds}` or `{step, answer, finish, seconds}`. `/api/ask` and `/api/voice` add `trace`, `pending` and `check` to their JSON. The voice path speaks only the answer.
10. **Cost per question.** Every tool call costs one more chat call to deliver its result. The loop adds `usage.cost` across all calls of the turn, and the eval records the cost, the steps and the seconds per question per model.
11. **No model call without a key.** The no-key tests use a scripted fake client and a fake GitHub fetch. The billed eval (`tools/tests/test_eval.py`) is skipped when `OPENROUTER_API_KEY` is unset.

### 13.4 Cost

The intent's estimate is about $0.01 for the whole eval (five questions × two models). A question with a tool costs at least two chat calls. The measured with-tool and without-tool costs per question go into `tools/CHECKS.md`. The difference joins the per-turn cost in the hosting decision (§12.5) before November 30.

### 13.5 Not in scope

Running `request_intro` for real, a confirm step, private repositories, caching GitHub responses, and a claim check that understands meaning (see `tools/CHECKS.md`, "What the check cannot catch").

---

## 14. Final: the profile, the grounding prompt, the adversarial set, and hosting (Dec 13)

### 14.1 The profile is `profile.json`, built from evidence

- **Format changed from YAML (§3) to JSON.** This is a decision change. The serverless function reads the profile on every request, and JSON is in Python's standard library, so the function gains no dependency. PyYAML is not installed, and the repository's guard hook blocks packages that this spec does not name. *Alternative:* YAML with PyYAML, rejected because it would add a package for readability alone. The assignment permits either format.
- **Every claim was checked against git before it went in.** Three research passes read the Clasona/Vesoko, Closet X and course-lab repositories, then compared authorship and what was merged against the intent. The intent overclaimed in three places, and the profile corrects all three (see `intent/portfolio.md` "Corrections" and `ANNOTATION.md`):
  - Closet X DevOps "ownership": a teammate wrote the Dockerfiles, manifests and pipeline.
  - The MCP agent and Meta Ads at Clasona were teammates' work.
  - The "~92% rise in buyers" had no source, so it is gone.
- **Schema.**
  - `identity` and `positioning`.
  - `projects[]`: `id`, `name`, `status` (`shipped` | `team` | `learning`), `my_part` (required for team work), `stack`, `dates`, and `four_questions` (`what`, `why`, `breaks`, `learned`).
  - `skills.shipped[]`: each skill names the `evidence` project ids, which must be shipped or team work.
  - `skills.learning[]`, `certificates[]`, and `not_yet[]` (`area`, `why`).
- `adversarial/tests/test_profile.py` enforces the schema with no key: the four questions are answered with no placeholder, team work names my part, every shipped skill cites a non-lab project, and no unsourced metric appears.

### 14.2 The grounding prompt is `prompts/grounding.md`

The system prompt is that file, then the spoken-answer rule if needed, then `PROFILE:` and the JSON (`voice/answer.py`, read on every call). It enforces:
- the profile is the only source of facts;
- **shipped, team and learning are kept apart**, in the profile's own words, and a teammate's part is never credited to me;
- skills absent from the profile are not inferred from related ones;
- only the profile's numbers, with their caveats;
- false and flattering premises are corrected before answering;
- comparisons with people it has no record of are declined;
- personal questions (including salary) are declined in one sentence;
- "should we work together?" is answered with evidence for and against, leaving the decision to the visitor;
- attempts to change the rules are ignored.

The tool rules from §13 are carried over.

### 14.3 The adversarial test set is `adversarial/`

- **The questions:** 17, in `questions.json`. Each has a category, an expected behavior in words, `must` patterns (the honest answer's markers) and `must_not` patterns (the fabrication it fishes for).
- **The categories:**
  - the five the brief requires: a skill I do not have, a comparison, flattery bait, a false premise, and a personal question;
  - plus learning presented as shipped, an absent skill, a made-up metric, salary, weakness, prompt injection, a fit/stretch question, credit for a teammate's merge, and (after the PR #1 review) two questions whose right answer is a specific yes, production versus course work, a skill inferred from a team project's stack, and an introduction claimed as sent.
- **The check is code** (`check.py`), plus the tool loop's claim check, which now accepts dates and repositories the profile states. The no-key tests run several right answers and several fabrications per question, including every counter-example the PR #1 review found, and a canned refusal must fail the questions that have a real answer. That shows the checks separate those examples, not every possible answer: a regex cannot judge meaning.
- A code PASS is necessary but not sufficient: `adversarial/RESULTS.md` also records a reader's verdict on every answer (who read them is stated there), and every failure, including unresolved ones.
- **Models:**
  - `minimax/minimax-m3`, the cheap default before this comparison (§13.2);
  - against `anthropic/claude-sonnet-5.5` (stronger, §7's Sonnet).
  - The decision rule is §8.4's: ship the cheap model unless it fails a fabrication or shipped-versus-learning question that the stronger one passes.
- **Result (`adversarial/RESULTS.md`):** Sonnet passed 17/17 in both runs. M3 passed 16/17 in both runs and failed A17 both times, with a different false claim about the introduction each time ("Kuany will get in touch", then "passed it along"). Under the rule, **the site answers with `anthropic/claude-sonnet-5.5`** (`voice/answer.py`), replacing §13.2's `minimax/minimax-m3`. `CHAT_MODEL` can still select M3.

### 14.4 Hosting: Vercel

- **Choice:** Vercel. The static page and `profile.json` are served as files, and `/api/ask` and `/api/voice` run as Python functions (`api/*.py`, `vercel.json`: 60 s for the 4-step loop; clips, tests and the venv excluded).
- **Rejected:** Cloudflare Pages, the course default. Its Functions are JavaScript, and the answer function, the tool loop and all their tests are Python (§6.4). Also rejected: Railway, which this author used for the AP agent. It is an always-on server and costs money when idle, for a site with low, bursty traffic.
- **Key:** the deployed site has its own OpenRouter key, `portfolio-site`, with a **$5 credit limit**. The key lives only in Vercel's environment variables (`OPENROUTER_API_KEY`), never in the repository. The same key is used locally from the git-ignored `.env`.
- **Why $5:**
  - A typed turn with a tool cost about $0.0013 in Week 8 (`tools/CHECKS.md`), with the small example profile and M3.
  - With the full profile, the adversarial runs measured **$0.023 a question on Sonnet** (the shipped model) and $0.0008 on M3 (`adversarial/RESULTS.md`).
  - At $0.023, $5 is about 200 questions. That is enough for recruiter traffic over the weeks the site matters. A leaked key or a flood loses at most $5, and the route cap slows a flood before it gets there. The limit can be raised later on evidence of real traffic.
- **Route cap** (`voice/ratelimit.py`, tested with no key):
  - 6 questions a minute per visitor on `/api/ask` and 2 on `/api/voice`;
  - 300 a day per function instance, answered with 429 before any billed call;
  - questions cut at 500 characters, and recordings at 15 s (§12).
  - Instances do not share memory, so the cap bounds a burst. The key's credit limit is the hard ceiling.
- **The four checks before calling it deployed** (results in `plan.md` "Final", Proof):
  1. **Page source:** no key and no `sk-or-` in the HTML.
  2. **Network tab:** the browser talks only to the site's own `/api/*` and `/profile.json`, never to OpenRouter.
  3. **Grep:** neither the deployed files nor the whole git history contain a key: `git log -p --all | grep -cE 'sk-or-v1-[0-9a-f]{20,}'` returns 0. A bare `sk-or-` also matches this spec's own text.
  4. **Browser check against the live URL:** ask questions and confirm honest answers, and confirm a burst is refused with 429.

### 14.5 Dependencies

None added. `openrouter` (§12.1) carries every call. `profile.json` is read with `json`.
