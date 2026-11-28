from quiz import Quiz
from questions import questions


def main():
    quiz = Quiz(0)
    for question in questions:
        quiz.update(
            question["question"], question["A"], question["B"],
            question["C"], question["D"], question["correct"],
        )


if __name__ == "__main__":
    main()
