from langgraph.graph import StateGraph

from planner import generate_plan
from vendor import get_vendors_semantic
from ranking import rank_vendors
from quote import generate_quotes

State = dict

# 🔹 Planner Agent (REAL)
def planner_agent(state):
    event = state["event"]
    budget = state["budget"]
    city = state["city"]

    plan = generate_plan(event, budget, city)

    return {
        **state,
        "plan": plan
    }

# 🔹 Vendor Agent (REAL)
def vendor_agent(state):
    event = state["event"]
    city = state["city"]
    budget = state["budget"]

    plan = state["plan"]

    vendor_results = {}

    for category in plan.get("vendors", []):
        query = f"{category} for {event}"

        vendors = get_vendors_semantic(query, city, category)
        ranked = rank_vendors(vendors, budget)

        vendor_results[category] = ranked

    return {
        **state,
        "vendors": vendor_results
    }

# 🔹 Quote Agent (REAL)
def quote_agent(state):
    event = state["event"]
    vendors = state["vendors"]

    quotes = generate_quotes(vendors, event)

    return {
        **state,
        "quotes": quotes
    }

# 🔥 BUILD GRAPH
builder = StateGraph(State)

builder.add_node("planner", planner_agent)
builder.add_node("vendor", vendor_agent)
builder.add_node("quote", quote_agent)

builder.set_entry_point("planner")
builder.add_edge("planner", "vendor")
builder.add_edge("vendor", "quote")

builder.set_finish_point("quote")

graph = builder.compile()