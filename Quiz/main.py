"""Command-line entry point for the Python practice quiz."""

import argparse
import random

from quiz import Quiz
from questions import questions


def main(argv=None):
    parser = argparse.ArgumentParser(description="Practice introductory Python concepts.")
    parser.add_argument("--count", type=int, default=len(questions), help="number of questions to play")
    parser.add_argument("--shuffle", action="store_true", help="randomize question order")
    parser.add_argument("--seed", type=int, help="reproduce a shuffled round")
    args = parser.parse_args(argv)
    if not 1 <= args.count <= len(questions):
        parser.error(f"--count must be between 1 and {len(questions)}")
    if args.seed is not None and not args.shuffle:
        parser.error("--seed requires --shuffle")

    round_questions = questions.copy()
    if args.shuffle:
        random.Random(args.seed).shuffle(round_questions)
    round_questions = round_questions[:args.count]
    quiz = Quiz()
    try:
        for index, question in enumerate(round_questions, start=1):
            print(f"\nQuestion {index}/{len(round_questions)}")
            if not quiz.update(
                question["question"], question["A"], question["B"],
                question["C"], question["D"], question["correct"],
            ):
                break
            print("Why:", question["explanation"])
    except (EOFError, KeyboardInterrupt):
        print("\nQuiz ended.")
    print(f"Score: {quiz.points}/{quiz.answered} answered ({len(round_questions)} available).")


if __name__ == "__main__":
    main()
