# Quiz

A dependency-free terminal game for practicing introductory Python concepts.
Each answer includes a short explanation, so the game doubles as a study tool.

## Play

Python 3.10 or newer is recommended. From the repository root:

```sh
python Quiz/main.py
python Quiz/main.py --count 4 --shuffle
python Quiz/main.py --count 4 --shuffle --seed 42
```

Enter A, B, C or D to answer. Input is case-insensitive, and invalid input
does not cost a turn. Enter Q or press Ctrl+C to finish early. The default
round uses all questions in their authored order; a seed reproduces the
same shuffled round without changing the original question bank.

## Maintain and release

Questions live in `Quiz/questions.py`. Give each question a unique prompt,
four distinct options, an A–D answer key and a useful explanation.

```sh
python -m unittest discover -s tests -v
python Quiz/main.py --help
```

Tests exercise score/quit behavior and the actual command-line entry point.
Before sharing a revision, run both commands in a clean checkout and play
one round without arguments. The source archive is sufficient; no package
installation is required.
