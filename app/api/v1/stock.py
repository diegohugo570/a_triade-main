from fastapi import APIRouter

from app.schemas.stock import AnalyzeReponse, Stock
from app.services.openai_service import OpenAIService

stock_router = APIRouter(prefix = "/v1/stock")

openai_service = OpenAIService()

@stock_router.post("/analyze", response_model = AnalyzeReponse)
def stock_analyze(stock: Stock):
    response = openai_service.get_response(stock.ticker, stock.period, stock.interval)
    return {
        "ticker": response.ticker,
        "reasoning": response.reasoning,
        "action": response.action,
        "confidence": response.confidence,
        "risks": response.risks,
        "opportunities": response.opportunities
    }
