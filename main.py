from fastapi import FastAPI
from fastapi import HTTPException
from fastapi import Request

from models import QueryRequest
from models import QueryResponse

from llm_service import ask_llm

from slowapi import Limiter
from slowapi.util import get_remote_address

app = FastAPI(
    title="AI Endpoint Project"
)

@app.get("/")
async def home():
    return {
        "message": "AI Endpoint is running successfully"
    }

limiter = Limiter(
    key_func=get_remote_address
)
app.state.limiter = limiter

@app.post(
    "/ask",
    response_model=QueryResponse
)

@limiter.limit("5/minute")
async def ask(
    request: Request,
    payload: QueryRequest
):

    try:

        answer = ask_llm(
            payload.query
        )

        return QueryResponse(
            success=True,
            answer=answer
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )