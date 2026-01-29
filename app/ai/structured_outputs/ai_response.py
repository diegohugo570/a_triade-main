from typing import List, Literal

from pydantic import BaseModel, Field


# 1. Definindo o Schema (O Molde)
class AIResponse(BaseModel):
  cot: str = Field(description = "cadeia de pensamento interna")
  ticker: str = Field(description = "Ticker analisado (por exemplo: APPL, AMZN...)")
  action: Literal["BUY", "SELL", "HOLD"] = Field(description = "Ação a ser tomada: BUY, HOLD ou SELL")
  confidence: float = Field(le = 1, ge = 0, description = "Confiança na resposta: entre 0 e 1")
  reasoning: str = Field(description = "explicação para o usuário, como especialista técnico em finanças, do porquê você tomou essa decisão")
  risks: List[str] = Field(description = "lista de strings com todos os riscos associados a essa ação a ser tomada (forneça links das notícias, se necessário, para provar o seu ponto)")
  opportunities: List[str] = Field(description = "lista de strings com todas as oportunidades associadas a essa ação a ser tomada (forneça links das notícias, se necessário, para provar o seu ponto)")