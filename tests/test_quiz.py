import io
import pathlib
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "Quiz"))

from main import main
from questions import questions
from quiz import Quiz


class QuizTests(unittest.TestCase):
    def test_retries_invalid_input_and_accepts_lowercase(self):
        quiz = Quiz()
        with patch("builtins.input", side_effect=["", "abc", " c "]), redirect_stdout(io.StringIO()) as output:
            self.assertTrue(quiz.update("Prompt", "A", "B", "C", "D", "C"))
        self.assertEqual((quiz.points, quiz.answered), (1, 1))
        self.assertIn("Please enter", output.getvalue())

    def test_wrong_answer_counts_only_attempt(self):
        quiz = Quiz()
        with patch("builtins.input", return_value="B"), redirect_stdout(io.StringIO()) as output:
            self.assertTrue(quiz.update("Prompt", "A", "B", "C", "D", "C"))
        self.assertEqual((quiz.points, quiz.answered), (0, 1))
        self.assertIn("Correct answer: C. C", output.getvalue())

    def test_quit_does_not_count_as_attempt(self):
        quiz = Quiz()
        with patch("builtins.input", return_value="Q"), redirect_stdout(io.StringIO()) as output:
            self.assertFalse(quiz.update("Prompt", "A", "B", "C", "D", "C"))
        self.assertEqual((quiz.points, quiz.answered), (0, 0))

    def test_eof_prints_partial_summary(self):
        with patch("builtins.input", side_effect=["C", EOFError]), redirect_stdout(io.StringIO()) as output:
            main([])
        self.assertIn("Score: 1/1 answered", output.getvalue())

    def test_question_bank_has_unique_prompts_and_valid_keys(self):
        self.assertEqual(len({q["question"] for q in questions}), len(questions))
        for question in questions:
            self.assertIn(question["correct"], "ABCD")


if __name__ == "__main__":
    unittest.main()

