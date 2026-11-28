class Quiz:
    def __init__(self, points=0):
        self.points = points
        self.answered = 0

    def game(self, question, A, B, C, D, correct):
        options = {"A": A, "B": B, "C": C, "D": D}
        if correct not in options:
            raise ValueError("The answer key must be one of A, B, C or D")
        print(question)
        for letter, option in options.items():
            print(f"{letter}. {option}")

        while True:
            answer = input("Answer (A–D, or Q to quit): ").strip().upper()
            if answer == "Q":
                return False
            if answer in options:
                break
            print("Please enter A, B, C, D or Q.")

        self.answered += 1
        if answer == correct:
            self.points += 1
            print("Correct!")
        else:
            print(f"Incorrect. Correct answer: {correct}. {options[correct]}")
        return True

    def update(self, question, A, B, C, D, correct):
        return self.game(question, A, B, C, D, correct)
