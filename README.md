# 📊 A Tríade — IA para Análise de Ações

Projeto **backend em Python** que combina **dados financeiros**, **notícias de mercado** e **Inteligência Artificial** para apoiar **análise de ações** e **tomada de decisão**.

A proposta da Tríade é unir três pilares:

1. 📈 **Dados de mercado** (preço, variação, indicadores)
2. 📰 **Contexto informacional** (notícias relevantes)
3. 🤖 **Raciocínio com LLMs** (análise estruturada e explicável)

---

## 🚀 Visão Geral

A aplicação expõe uma **API REST** construída com **FastAPI**, capaz de:

* Consultar informações de ações
* Coletar notícias financeiras relacionadas
* Enviar esses dados para um **LLM**
* Retornar uma **análise estruturada**, pronta para uso em produtos, dashboards ou agentes

Arquitetura pensada para **escalabilidade**, **organização por camadas** e **fácil evolução para RAG ou agentes autônomos**.

---

## 🧠 Arquitetura

O projeto segue uma separação clara de responsabilidades:

* **API** → Camada de exposição (FastAPI)
* **Services** → Regras de negócio e integrações externas
* **AI** → Prompts, outputs estruturados e comunicação com LLMs
* **Schemas** → Contratos de entrada e saída (Pydantic)
* **Core** → Configurações globais

---

## 🛠️ Tecnologias Utilizadas

### 🐍 Backend

* Python 3.11+
* FastAPI
* Pydantic
* Poetry
* Docker

### 🤖 Inteligência Artificial

* OpenAI API
* Prompt Engineering
* Structured Outputs (respostas tipadas)

### 📊 Dados & Serviços

* APIs de dados financeiros
* APIs de notícias

---

## 📁 Estrutura do Projeto

```
a_triade/
│
├── app/
│   ├── main.py               # Ponto de entrada da aplicação
│   ├── core/                 # Configurações globais
│   │   └── settings.py
│   ├── api/
│   │   └── v1/
│   │       └── stock.py      # Endpoints de ações
│   ├── services/             # Integrações e regras de negócio
│   │   ├── finance.py        # Dados financeiros
│   │   ├── news.py           # Notícias de mercado
│   │   └── openai_service.py # Integração com LLM
│   ├── ai/
│   │   ├── prompts/          # System e Human Prompts
│   │   └── structured_outputs/
│   │       └── ai_response.py
│   └── schemas/              # Schemas Pydantic
│       └── stock.py
│
├── Dockerfile
├── pyproject.toml
├── poetry.lock
└── README.md
```

---

## 🔌 Endpoints Principais

### 📈 Análise de Ações

Endpoint responsável por:

* Receber o ticker
* Buscar dados financeiros
* Buscar notícias relacionadas
* Gerar análise com IA

Exemplo (conceitual):

```
GET /api/v1/stock/{ticker}
```

Resposta:

* Dados de mercado
* Resumo de notícias
* Análise estruturada gerada por LLM

---

## ⚙️ Como Rodar o Projeto

### ▶️ Local (Poetry)

```bash
poetry install
poetry run uvicorn app.main:app --reload
```

Acesse:

* API: [http://localhost:8000](http://localhost:8000)
* Docs (Swagger): [http://localhost:8000/docs](http://localhost:8000/docs)

---

### 🐳 Docker

```bash
docker build -t a-triade .
docker run -p 8000:8000 a-triade
```

---

## 🧪 Próximas Evoluções (Roadmap)

* 🔹 Implementar **RAG** com dados históricos
* 🔹 Suporte a múltiplos ativos por requisição
* 🔹 Cache de respostas (Redis)
* 🔹 Agentes autônomos para monitoramento contínuo
* 🔹 Frontend para visualização das análises

---

## 🎯 Objetivo do Projeto

Este projeto foi criado com foco em:

* Demonstrar **arquitetura moderna de IA**
* Uso prático de **LLMs em produtos reais**
* Integração entre **dados, contexto e raciocínio**

Ideal como base para:

* Plataformas de investimento
* Assistentes financeiros
* Produtos de análise de mercado

---

⭐ Se este projeto te ajudou ou serviu como referência, considere deixar uma estrela!
