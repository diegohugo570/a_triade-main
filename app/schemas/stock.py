from typing import List, Literal

from pydantic import BaseModel


class Stock(BaseModel):
    ticker: str
    period: str = "1y"
    interval: str = "1d"

class AnalyzeReponse(BaseModel):
    ticker: str
    reasoning: str
    action: Literal["BUY", "HOLD", "SELL"]
    confidence: float
    risks: List[str]
    opportunities: List[str]