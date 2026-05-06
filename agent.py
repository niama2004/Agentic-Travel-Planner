# agent.py
import requests
from langchain.tools import tool
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage

# ── Tools ─────────────────────────────────────────────────────────

@tool
def search_destination(destination: str) -> str:
    """Search for tourist attractions, landmarks and activities for a travel destination."""
    try:
        r = requests.get("http://localhost:3001/search", params={"destination": destination}, timeout=5)
        return str(r.json())
    except Exception as e:
        return f"Error: {e}"

@tool
def estimate_budget(destination_and_days: str) -> str:
    """Estimate travel budget. Input format: 'destination,days' e.g. 'barcelona,5'"""
    try:
        parts = destination_and_days.split(",")
        destination = parts[0].strip()
        days = int(parts[1].strip())
        r = requests.get("http://localhost:3002/estimate",
                         params={"destination": destination, "days": days}, timeout=5)
        return str(r.json())
    except Exception as e:
        return f"Error: {e}"

@tool
def get_weather(destination: str) -> str:
    """Get weather information for a travel destination."""
    try:
        r = requests.get("http://localhost:3003/weather",
                         params={"destination": destination}, timeout=5)
        return str(r.json())
    except Exception as e:
        return f"Error: {e}"

@tool
def convert_currency(amount_and_currencies: str) -> str:
    """Convert currency. Input format: 'amount,FROM,TO' e.g. '500,USD,EUR'"""
    try:
        parts = amount_and_currencies.split(",")
        amount = float(parts[0].strip())
        from_c = parts[1].strip()
        to_c = parts[2].strip()
        r = requests.get("http://localhost:3004/convert",
                         params={"amount": amount, "from_currency": from_c, "to_currency": to_c},
                         timeout=5)
        return str(r.json())
    except Exception as e:
        return f"Error: {e}"

@tool
def calculate(expression: str) -> str:
    """Perform arithmetic calculations. Input: a math expression like '120 * 5 + 200'"""
    try:
        r = requests.get("http://localhost:3005/calculate",
                         params={"expression": expression}, timeout=5)
        return str(r.json())
    except Exception as e:
        return f"Error: {e}"

# ── LangGraph Agent ───────────────────────────────────────────────

tools = [search_destination, estimate_budget, get_weather, convert_currency, calculate]

llm = ChatOllama(model="llama3.2:3b", temperature=0.0)
llm_with_tools = llm.bind_tools(tools)

tools_map = {t.name: t for t in tools}

def run_travel_agent(user_request: str) -> str:
    messages = [HumanMessage(content=f"""You are a travel planning assistant.
For this request, use the available tools to build a complete travel plan.
Always search destination, estimate budget, check weather, and convert currency if needed.

Request: {user_request}""")]

    # Agentic loop — max 8 iterations
    for _ in range(8):
        response = llm_with_tools.invoke(messages)
        messages.append(response)

        # Si pas de tool calls → réponse finale
        if not response.tool_calls:
            return response.content

        # Exécuter chaque tool call
        from langchain_core.messages import ToolMessage
        for tc in response.tool_calls:
            tool_fn = tools_map.get(tc["name"])
            if tool_fn:
                result = tool_fn.invoke(tc["args"])
                messages.append(ToolMessage(content=str(result), tool_call_id=tc["id"]))

    return messages[-1].content if messages else "No response generated."