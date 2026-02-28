from agent.agent import build_agent

# Singleton agent instance
agent_instance = build_agent()

def run_agent(question: str):
    return agent_instance.run(question)