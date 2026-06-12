from fastapi import APIRouter,Form,HTTPException
from app.models.schemas import (
    QuestionRequest,AnswerResponse
)
from app.services.rag_service import (
    ask_question
)

router = APIRouter(prefix="/api", tags=["Python QA Chatbot"])


@router.post("/ask",response_model=AnswerResponse
)
async def ask(question: str = Form(...)):
    try:
        if not question.strip():
            raise HTTPException(
                status_code=400,
                detail="Question cannot be empty."
            )
        result = await ask_question(
            question
        )
        return {
            "question":
                question,

            "answer":
                result["answer"],

            "sources":
                result["sources"]
        }

    except HTTPException:
        raise
    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Internal Server Error: {str(e)}"
        )


@router.get("/health")
def health():
    try:
        return {
            "status": "healthy"
        }
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Health check failed."
        )