import unittest
from pathlib import Path

from skanllm_core import events

ROOT = Path(__file__).resolve().parents[1]


class QtEventCoverageTests(unittest.TestCase):
    def test_desktop_renders_every_progress_event(self):
        source = (ROOT / "src/skanllm_qt/qt.py").read_text(encoding="utf-8")
        for kind in sorted(events.PROGRESS_EVENTS):
            self.assertIn(f'"{kind}"', source, kind)


if __name__ == "__main__":
    unittest.main()
