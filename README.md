# Quiz

A short terminal game for practicing introductory Python concepts.

## Play

Run with Python 3. No third-party packages are needed.

```sh
python Quiz/main.py
```

Enter A, B, C or D to answer. Input is case-insensitive. Invalid input
does not cost a turn. Enter Q to finish early and see the current score.

The question bank is in `Quiz/questions.py`. Each question has a distinct
prompt, four choices, and one answer key.

## Test

```sh
python -m unittest discover -s tests -v
```
