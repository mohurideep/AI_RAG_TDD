"""
QAService handles question answering logic.

Responsibilities:
- receives a user question
- (later) will call retrieval
- (later) will call LLM
- for now returns a dummy answer

method:
ask(question: str) -> str
"""

class QAService:
    def __init__(self):
        pass
    async def answer_question(self, question: str) -> str:
        # Simulate a call to a language model
        return f"The answer to '{question}' is ..."