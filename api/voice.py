"""POST /api/voice on Vercel: audio in, transcript + answer + spoken answer out (spec.md §12)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "voice"))

from web import Handler


class handler(Handler):  # Vercel's scanner needs `handler` defined in this file
    pass
