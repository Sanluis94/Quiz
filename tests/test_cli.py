import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "Quiz" / "main.py"


class CliTests(unittest.TestCase):
    def run_quiz(self, args, answers=""):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args], input=answers,
            text=True, capture_output=True, timeout=5, check=False,
        )

    def test_seed_reproduces_limited_round_and_answers_explain_why(self):
        args = ["--count", "2", "--shuffle", "--seed", "41"]
        first = self.run_quiz(args, "A\nB\n")
        second = self.run_quiz(args, "A\nB\n")
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertEqual(first.stdout, second.stdout)
        self.assertEqual(first.stdout.count("Why: "), 2)
        self.assertIn("Question 2/2", first.stdout)
        self.assertIn("/2 answered (2 available)", first.stdout)

    def test_invalid_count_is_usage_error_before_play(self):
        result = self.run_quiz(["--count", "0"])
        self.assertEqual(result.returncode, 2)
        self.assertIn("--count must be between", result.stderr)
        self.assertNotIn("Question", result.stdout)

    def test_seed_requires_shuffle(self):
        result = self.run_quiz(["--seed", "2"])
        self.assertEqual(result.returncode, 2)
        self.assertIn("--seed requires --shuffle", result.stderr)
