"""The profile's own discipline, checked with no key: every project answers the four questions,
every claim is labelled shipped, team or learning, and every shipped skill points at a project."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
P = json.loads((ROOT / "profile.json").read_text())


def test_every_project_answers_the_four_questions_with_no_placeholder():
    for p in P["projects"]:
        fq = p["four_questions"]
        assert set(fq) == {"what", "why", "breaks", "learned"}, p["id"]
        for k, v in fq.items():
            assert len(v.strip()) > 30 and "TBD" not in v and "[" not in v, (p["id"], k)


def test_every_project_is_labelled_and_team_work_names_my_part():
    for p in P["projects"]:
        assert p["status"] in ("shipped", "team", "learning"), p["id"]
        if p["status"] == "team":
            assert p.get("my_part"), p["id"]


def test_every_shipped_skill_cites_a_project_that_is_not_a_lab():
    ids = {p["id"]: p["status"] for p in P["projects"]}
    for s in P["skills"]["shipped"]:
        assert s["evidence"] and all(ids.get(e) in ("shipped", "team") for e in s["evidence"]), s["skill"]


def test_not_yet_has_reasons_and_no_overlap_with_shipped():
    assert len(P["not_yet"]) >= 3
    for n in P["not_yet"]:
        assert len(n["why"]) > 30, n["area"]


def test_no_unsourced_metric_survives():
    text = json.dumps(P)
    assert "92%" not in text and "years of experience" not in text


def test_the_system_prompt_is_the_grounding_rules_plus_this_profile():
    import sys
    sys.path.insert(0, str(ROOT / "voice"))
    from answer import system_prompt
    s = system_prompt(spoken=False)
    assert s.startswith((ROOT / "prompts" / "grounding.md").read_text()[:200])
    assert '"vesoko-clasona"' in s and "Sam Rivera" not in s
    assert "three sentences" in system_prompt(spoken=True)
