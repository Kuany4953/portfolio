"""The chatbot's answer function. The typed path (/api/ask) and the voice path (/api/voice) both call it.

Since Week 8 every answer goes through the tool loop (tools/tool_loop.py, spec §13): the model may
ask for recent_commits (my public GitHub repositories) or request_intro (held, never run), our code
validates and runs or refuses each request, and the loop stops at four steps. The trace comes back
with the answer.

The system prompt is prompts/grounding.md (the rules) followed by profile.json (the record), both
read on every call so the deployed function always answers from the committed files.
"""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))     # the repository root, for tools/

from tools.tool_loop import MAX_STEPS, run

ROOT = Path(__file__).resolve().parent.parent
PROFILE_PATH = ROOT / "profile.json"
RULES_PATH = ROOT / "prompts" / "grounding.md"
CHAT_MODEL = os.environ.get("CHAT_MODEL", "anthropic/claude-sonnet-5.5")     # spec §14.3; was minimax-m3 (§13.2)

SPOKEN = """
This answer will be read aloud: at most three sentences, plain text, no markdown, no lists, no URLs."""


def system_prompt(spoken: bool) -> str:
    profile = json.loads(PROFILE_PATH.read_text())
    return RULES_PATH.read_text() + (SPOKEN if spoken else "") + "\n\nPROFILE:\n" + json.dumps(profile, indent=1)


def answer_turn(client, question: str, spoken: bool = False, model: str | None = None) -> dict:
    """One question through the tool loop: {"answer", "trace", "stopped_by", "cost", "pending", "check", "model"}."""
    return run(client, system_prompt(spoken), question, model=model or CHAT_MODEL, max_steps=MAX_STEPS)


def answer(client, question: str, spoken: bool = False) -> tuple[str, float | None]:
    """The (text, cost) pair voice_turn expects; the trace is in answer_turn."""
    r = answer_turn(client, question, spoken)
    return r["answer"], r["cost"]
