# Quiz Game

A terminal quiz built from three pieces: `Question` holds a question and its answer, `QuizBrain` tracks the score and serves the next one, and `data.py` holds the question bank. The final score prints when the bank runs out.

```bash
python3 main.py
```

The point of the exercise is the split between data, model and logic rather than the quiz itself.

The bank is mixed: some entries are true/false, some are multiple choice. The prompt says `'True/False'` throughout, and only the question and its answer are loaded, so a multiple-choice entry is answered by typing the answer text. Answers are compared case-insensitively. Standard library only.
