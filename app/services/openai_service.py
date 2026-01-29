# 1. Definição do Prompt
from datetime import datetime, timedelta, timezone

from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI

from app.ai.prompts.human_prompt import HUMAN_PROMPT
from app.ai.prompts.system_prompt import SYSTEM_PROMPT
from app.ai.structured_outputs.ai_response import AIResponse
from app.core.settings import settings
from app.services.finance import Finance
from app.services.news import News


class OpenAIService:

    def __init__(self, model_name: str = "gpt-5.1", temperature: float = 0.2):
        self.model_name = model_name
        self.temperature = temperature
        self.model_structured = ChatOpenAI(model = model_name, temperature = temperature, api_key = settings.OPENAI_API_KEY).with_structured_output(AIResponse)

    def build_system_prompt(self, ticker: str, period: str, interval: str) -> BaseMessage:
        data_hoje_utc = datetime.now(timezone.utc)
        data_hoje = (data_hoje_utc - timedelta(hours=3)).strftime("%d/%m/%Y %H:%M:%S")

        SYSTEM_PROMPT_FINAL = SYSTEM_PROMPT.replace('{INTERVAL}', interval)\
                                           .replace('{TICKER}', ticker)\
                                           .replace('{PERIOD}', period)\
                                           .replace('{data_hoje}', data_hoje)
        return SystemMessage(content = SYSTEM_PROMPT_FINAL)

    def build_human_prompt(self, ticker: str, period: str, interval: str) -> BaseMessage:

        # Informações estatísticas
        finance = Finance(ticker, period, interval)
        string_estatisticas_financas = finance.get_text_summary()

        # Informações Notícias
        news = News(ticker)
        string_news = news.get_text_summary()

        HUMAN_PROMPT_FINAL = HUMAN_PROMPT.replace('{STOCK_STATISTICS_STRING}', string_estatisticas_financas)\
                                         .replace('{NEWS_INFORMATION}', string_news)\
                                         .replace('{TICKER}', ticker)

        return HumanMessage(content = HUMAN_PROMPT_FINAL)

    def get_response(self, ticker: str, period: str, interval: str) -> AIResponse:
        messages = [
            self.build_system_prompt(ticker, period, interval),
            self.build_human_prompt(ticker, period, interval)
        ]

        response = self.model_structured.invoke(messages)
        return response