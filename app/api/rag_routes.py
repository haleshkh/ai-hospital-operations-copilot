from fastapi import APIRouter

from app.schemas.question_schema import QuestionRequest
from app.rag.qa import ask_question

router = APIRouter()


@router.post("/ask")
def ask_rag(request: QuestionRequest):

    answer = ask_question(
        request.question
    )

    return {
        "question": request.question,
        "answer": answer
    }