from fastapi import FastAPI
from agents import graph   # your langgraph file

# ✅ FIRST create app
app = FastAPI()

# ✅ THEN define routes
@app.get("/agent-plan")
def agent_plan(event: str, budget: int, city: str):

    result = graph.invoke({
        "event": event,
        "budget": budget,
        "city": city
    })

    return result