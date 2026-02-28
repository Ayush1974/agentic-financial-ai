from langchain.agents import initialize_agent, Tool
from langchain_community.llms import Ollama
from agent.tools import (
    get_all_transactions,
    summarize_expenses,
    anomaly_report,
    semantic_search,
    budget_forecast,
)

def build_agent():
    llm = Ollama(model="mistral")

    tools = [
        Tool(
            name="All Transactions",
            func=get_all_transactions,
            description="Fetch all transactions",
        ),
        Tool(
            name="Expense Summary",
            func=summarize_expenses,
            description="Summarize expenses",
        ),
        Tool(
            name="Anomaly Detection",
            func=anomaly_report,
            description="Detect unusual transactions",
        ),
        Tool(
            name="Semantic Search",
            func=semantic_search,
            description="Search similar transactions",
        ),
        Tool(
            name="Budget Forecast",
            func=budget_forecast,
            description="Predict future expense",
        ),
    ]

    # 🔴 FIX: use zero-shot agent (no chat_history required)
    agent = initialize_agent(
        tools=tools,
        llm=llm,
        agent="zero-shot-react-description",
        verbose=True,
    )

    return agent