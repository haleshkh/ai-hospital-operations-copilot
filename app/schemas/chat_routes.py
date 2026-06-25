from fastapi import APIRouter

from app.schemas.chat_schema import ChatRequest
from app.graph.hospital_graph import hospital_graph

router = APIRouter()


@router.post("/chat")
def chat(request: ChatRequest):

    result = hospital_graph.invoke(
        {
            "query": request.query,
            "route": "",
            "response": ""
        }
    )

    return {
        "query": request.query,
        "response": result["response"]
    }