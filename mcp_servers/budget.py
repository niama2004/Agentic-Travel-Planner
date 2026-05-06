from fastapi import FastAPI
import uvicorn

app = FastAPI(title="Budget Calculator MCP")

COST_INDEX = {
    "barcelona": {"hotel": 120, "food": 50, "transport": 15, "activities": 40},
    "paris":     {"hotel": 180, "food": 70, "transport": 20, "activities": 50},
    "tokyo":     {"hotel": 130, "food": 45, "transport": 25, "activities": 35},
    "default":   {"hotel": 100, "food": 40, "transport": 15, "activities": 30},
}

@app.get("/estimate")
def estimate_budget(destination: str, days: int):
    key = destination.lower().strip()
    costs = COST_INDEX.get(key, COST_INDEX["default"])
    daily = sum(costs.values())
    total = daily * days
    return {
        "destination": destination,
        "days": days,
        "daily_breakdown": costs,
        "daily_total_usd": daily,
        "total_estimated_usd": total,
        "budget_tier": "mid-range"
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=3002)