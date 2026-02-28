from fastapi import FastAPI, HTTPException
from agent.runner import run_agent

app = FastAPI(title="Agentic Transaction AI")

@app.post("/ask")
def ask(data: dict):
    try:
        question = data.get("question", "")
        if not question:
            return {"answer": "Please provide a question"}

        result = run_agent(question)
        return {"answer": result}

    except Exception as e:
        print("AGENT ERROR:", str(e))
        raise HTTPException(status_code=500, detail=str(e))