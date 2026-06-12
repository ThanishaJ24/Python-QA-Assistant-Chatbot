from pydantic import BaseModel
from typing import List


class QuestionRequest(BaseModel):
    question: str


class Source(BaseModel):
    question_id: int
    title: str
    tags: str
    answer_score: int


class AnswerResponse(BaseModel):
    question: str
    answer: str
    sources: List[Source]