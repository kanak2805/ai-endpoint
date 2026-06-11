from pydantic import BaseModel


class QueryRequest(BaseModel):
    query: str


class QueryResponse(BaseModel):
    success: bool
    answer: str


class ErrorResponse(BaseModel):
    success: bool
    error: str