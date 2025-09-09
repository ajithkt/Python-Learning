#JSON module can read a list of dictionaries or a dictionary of dictionaries.

import json

with open("questions_data.json","r") as file:
    content = file.read()

data = json.loads(content)

for questions in data:
    print(questions["question"])
    for index, alternative in enumerate(questions["alternatives"]):
        print(f"{index+1} - {alternative}")
    user_answer_choice= int(input("Enter your answer: "))
    questions["user_answer_choice"] = user_answer_choice

score = 0

for questions in data:
    if questions["user_answer_choice"] == questions["correct_answer"]:
        score = score + 1
        result = "Correct Answer"
    else:
        result = "Wrong Answer"

    message = f"{index+1} - {result} : Your choice was {questions['user_answer_choice']} Correct Answer is {questions['correct_answer']}"
    print(message)

print(f"{score}/{len(data)}")