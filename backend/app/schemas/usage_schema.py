
from pydantic import BaseModel


class UsageRecordResponse(BaseModel):
    user_id: str
    conversation_id: str
    model: str

    input_tokens: int
    output_tokens: int
    thoughts_tokens: int
    tool_use_prompt_tokens: int
    total_tokens: int

    input_cost_usd: float
    output_cost_usd: float
    total_cost_usd: float


class UsageSummaryResponse(BaseModel):
    total_requests: int
    total_input_tokens: int
    total_output_tokens: int
    total_thoughts_tokens: int
    total_tokens: int

    total_input_cost_usd: float
    total_output_cost_usd: float
    total_cost_usd: float
