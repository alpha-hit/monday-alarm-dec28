#!/usr/bin/env python3
"""Tests for the Monday-alarm excuse entry. Stdlib only."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import main  # noqa: E402


class TestLine(unittest.TestCase):
    def test_one_line_within_limit(self):
        self.assertNotIn("\n", main.LINE)
        self.assertLessEqual(len(main.LINE), 160)
        self.assertGreater(len(main.LINE), 0)

    def test_mentions_alarm_and_monday(self):
        low = main.LINE.lower()
        self.assertIn("alarm", low)
        self.assertIn("monday", low)


class TestProgram(unittest.TestCase):
    def test_writes_entry_txt_to_output_dir(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            result = subprocess.run(
                [sys.executable, str(Path(__file__).parent / "main.py")],
                capture_output=True, text=True, env=env, check=True,
            )
            written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
            self.assertEqual(written, main.LINE + "\n")
            self.assertEqual(result.stdout.strip(), main.LINE)

    def test_deterministic(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            outs = []
            for _ in range(2):
                subprocess.run(
                    [sys.executable, str(Path(__file__).parent / "main.py")],
                    capture_output=True, text=True, env=env, check=True,
                )
                outs.append((Path(tmp) / "entry.txt").read_bytes())
            self.assertEqual(outs[0], outs[1])


if __name__ == "__main__":
    unittest.main(verbosity=2)
