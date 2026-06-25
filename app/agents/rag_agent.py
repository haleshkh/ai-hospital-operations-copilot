from app.rag.qa import ask_question


def rag_agent(state):

    question = state["query"]

    answer = ask_question(question)

    state["response"] = answer

    return state