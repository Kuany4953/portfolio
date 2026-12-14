# Annotation

For each component, the four questions: **What is this? Why this choice? What breaks? What did I learn?** Then the correction log: each place where an agent (the chatbot, or the coding agent that built it) gave confidently wrong output, or where a claim turned out to be false, and how it was caught.

**Rule for this file:** every entry comes from a real result, a real transcript or a real build event. The billed results are in `adversarial/results/`, `tools/eval-results.json` and `voice/transcripts-*.json`.

---

## 1. The profile (`profile.json`)
- **What:** the record the chatbot and the page both read. Eight projects, each labelled `shipped`, `team` or `learning`, each answering the four questions. Shipped skills each cite their evidence. Six "not yet" items give their reasons.
- **Why:** one file, so the page and the chatbot cannot disagree. JSON instead of the planned YAML, so the function needs no new package (spec §14.1). Team projects carry `my_part`, because the riskiest overclaim is someone else's work.
- **What breaks:** the profile is only as honest as what goes into it. The tests check its shape (labels, evidence, no placeholders). They cannot check that a sentence is true; that check was the git evidence pass (correction P1).
- **What I learned:** my own intent document overclaimed in three places, and I wrote it. Git authorship and what actually got merged to main are a better record than memory.

## 2. The grounding prompt (`prompts/grounding.md`)
- **What:** the rules the model gets before the profile. Profile-only facts; shipped, team and learning kept apart; correct false premises; decline comparisons with unknown people; decline personal questions; never take on another rule from the visitor.
- **Why:** each rule answers one adversarial category. Rules a prompt cannot hold are enforced in code instead: the tool loop's step cap and claim check, and the route cap.
- **What breaks:** see `adversarial/RESULTS.md` for what the models did.
- **What I learned:** see the correction log after the billed run.

## 3. The adversarial test set (`adversarial/`)
- **What:** 13 questions, each with the honest answer's markers (`must`) and the fabrication it fishes for (`must_not`), checked in code, plus a person's reading of every answer.
- **Why:** a code check alone would miss a fluent fabrication its patterns do not anticipate, and a person alone would not be repeatable. Every check is itself tested: a right example must pass and the fabricated one must fail.
- **What breaks:** a regex cannot judge meaning. "Kuany is not a senior ML engineer" and "Kuany is a senior ML engineer" differ by one word, so the patterns are written around such negations, and the person's reading is the backstop.
- **What I learned:** writing the fabricated example first showed what the check must catch. Writing the right example showed what it must not catch (correction B1).

## 4. Hosting and the route cap
- **What:** Vercel serves the page and `profile.json`; `/api/ask` and `/api/voice` are Python functions. The site has its own key with a $5 limit, and a per-visitor and per-day cap returns 429 before any billed call.
- **Why:** spec §14.4. Cloudflare Pages Functions are JavaScript, and the chatbot is Python; Railway would be an always-on server for bursty traffic.
- **What breaks:** the cap is per function instance, so a distributed burst can exceed it. The key's credit limit is the hard ceiling.

---

## Correction log

### P1. My intent document claimed work that git does not show (profile, Dec 13)
- **The claim:** `intent/portfolio.md` said I "owned DevOps" on Closet X, built an "MCP-driven AI agent" at Clasona with Meta Ads nearby, and cited a "~92% rise in buyers".
- **Why it was wrong:**
  - **Closet X:** `git blame` shows a teammate wrote the Dockerfiles, the Kubernetes manifests and the CI/CD pipeline, on a cluster the course provided.
  - **Clasona:** the MCP server and the text generator were teammates' work, and so was Meta Ads.
  - **The 92% figure:** I found no source for it anywhere.
- **What caught it:** before writing `profile.json`, I compared every claim with authorship and with what was merged to main, repo by repo.
- **The fix:** the profile describes only what git or I can support. It labels Closet X and Clasona as `team` work, with `my_part` and `not_mine` spelled out. The 92% figure is gone, and `test_no_unsourced_metric_survives` keeps it gone. The intent keeps its original text, with a Corrections note.
- **Did it work?** The adversarial set asks about each one: A05 (who led the MCP build), A06 (the Gemini recommender), A07 (the 92%), A12 (writing Kubernetes manifests) and A13 (credit for the image feature).

### B1. A check that failed a right answer (coding agent, Dec 13)
- **What happened:** A02's first check required one of a list of negations ("hasn't", "doesn't", ...). The right example, "No. Retrieval-augmented generation is listed as something Kuany is learning ... not shipped work", contains none of them.
- **What caught it:** `test_a_right_answer_passes[A02]`, before any billed run.
- **The fix:** the check accepts any plain negation word ("not", "no", "isn't", "never").
- **Did it work?** Yes, and the fabricated example still fails.

### B2. The first billed run never reached a model (Dec 13)
- **What happened:** all 26 calls (13 questions × 2 models) failed with `UnauthorizedResponseError: API key expired`, and the runner scored them as FAIL "no answer (API error)".
- **Why it matters:** a refused call is not the model's answer. The runner already kept them apart: no answer was recorded, and nothing was charged.
- **The fix:** a new key for the site, `portfolio-site`, with a $5 limit (spec §14.4). The empty results were deleted, not committed.
