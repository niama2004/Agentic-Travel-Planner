# app.py
import streamlit as st
import requests
from agent import run_travel_agent

st.set_page_config(page_title="Agentic Travel Planner", page_icon="✈️", layout="wide")

st.title("✈️ Agentic Travel Planning Assistant")
st.caption("Powered by LangChain + Ollama + MCP Tools")

# Status des serveurs MCP
st.subheader("🔌 MCP Servers Status")
servers = {
    "Travel Search": 3001,
    "Budget Calculator": 3002,
    "Weather": 3003,
    "Currency Converter": 3004,
    "Calculator": 3005,
}
cols = st.columns(5)
for col, (name, port) in zip(cols, servers.items()):
    try:
        requests.get(f"http://localhost:{port}/docs", timeout=1)
        col.success(f"✅ {name}")
    except:
        col.error(f"❌ {name}")

st.divider()

# Exemples de requêtes
st.subheader("💡 Exemple de requêtes")
examples = [
    "Plan a 5-day trip to Barcelona with budget in EUR",
    "I want to visit Tokyo for 7 days, what will it cost in MAD?",
    "Plan a 3-day trip to Paris, convert budget to GBP",
]
for ex in examples:
    if st.button(ex, key=ex):
        st.session_state.query = ex

query = st.text_area(
    "Describe your trip request",
    value=st.session_state.get("query", ""),
    placeholder="Plan a 5-day trip to Barcelona with an estimated budget in EUR...",
    height=100
)

if st.button("🗺️ Plan My Trip", type="primary") and query:
    with st.spinner("🤖 Agent is reasoning and calling tools... (this may take 1–2 minutes)"):
        result = run_travel_agent(query)

    st.subheader("📋 Your Travel Plan")
    st.write(result)