from fastapi import FastAPI
import uvicorn

app = FastAPI(title="Weather MCP")

WEATHER_DATA = {
    "barcelona": {"temp_c": 22, "condition": "Sunny", "humidity": 60, "advice": "Great for outdoor activities"},
    "paris":     {"temp_c": 15, "condition": "Partly cloudy", "humidity": 70, "advice": "Bring a light jacket"},
    "tokyo":     {"temp_c": 18, "condition": "Clear", "humidity": 65, "advice": "Perfect sightseeing weather"},
    "default":   {"temp_c": 20, "condition": "Variable", "humidity": 65, "advice": "Check local forecast"},
}

@app.get("/weather")
def get_weather(destination: str, month: str = "May"):
    key = destination.lower().strip()
    data = WEATHER_DATA.get(key, WEATHER_DATA["default"])
    return {
        "destination": destination,
        "month": month,
        "temperature_celsius": data["temp_c"],
        "condition": data["condition"],
        "humidity_percent": data["humidity"],
        "activity_advice": data["advice"],
        "outdoor_friendly": data["temp_c"] > 15 and "rain" not in data["condition"].lower()
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=3003)