from question_model import Question
from data import question_data
from quiz_brain import QuizBrain
question_bank = []

# Creating a list of Question objects each containing diff text and answer
for question in question_data:
    question_bank.append(Question(question['question'], question['correct_answer']))

quiz = QuizBrain(question_bank)
while quiz.still_has_questions():
    quiz.next_question()
print("You've Completed the quiz!")
print(f"Your final score was: {quiz.score}/{quiz.question_number}")

