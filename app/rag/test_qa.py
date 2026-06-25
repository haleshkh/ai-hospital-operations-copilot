from app.rag.qa import ask_question

question = "What is the patient's blood sugar level?"

answer = ask_question(question)

print(answer)