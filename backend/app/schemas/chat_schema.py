from typing import Optional
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    user_id: str
    conversation_id: Optional[str] = None
    question: str = Field(..., min_length=1)



class UsageDetails(BaseModel):
    model: str
    input_tokens: int
    output_tokens: int
    thoughts_tokens: int
    tool_use_prompt_tokens: int
    total_tokens: int
    input_cost_usd: float
    output_cost_usd: float
    total_cost_usd: float



class ChatResponse(BaseModel):
    success: bool
    conversation_id: str
    question: str
    answer: str
    usage: UsageDetails