# Request and response models for the Ask API
# AskRequest contains question: str
# AskResponse contains answer: str

from pydantic import BaseModel


class AskResponse(BaseModel):
    answer: str

class AskRequest(BaseModel):
    question: str