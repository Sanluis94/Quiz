from quiz import Quiz
from questions import questions


def main():
    quiz = Quiz(0)
    try:
        for question in questions:
            if not quiz.update(
                question["question"], question["A"], question["B"],
                question["C"], question["D"], question["correct"],
            ):
                break
    except (EOFError, KeyboardInterrupt):
        print("\nQuiz ended.")
    print(f"Score: {quiz.points}/{quiz.answered} answered ({len(questions)} available).")


if __name__ == "__main__":
    main()
