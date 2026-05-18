from pydantic import BaseModel

class Base(BaseModel):
    pass


class AskRequest(Base):
    question: str

class AskResponse(Base):
    answer: str
    sources: list

