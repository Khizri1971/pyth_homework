import sys
from pathlib import Path

ROOT = Path(__file__).parent
LESSON = ROOT / "lesson_10"
for p in (ROOT, LESSON):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))
