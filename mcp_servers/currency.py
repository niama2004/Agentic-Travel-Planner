from fastapi import FastAPI
import uvicorn

app = FastAPI(title="Currency Converter MCP")

RATES = {
    "EUR": 0.92, "GBP": 0.79, "JPY": 149.5,
    "MAD": 10.1, "CAD": 1.36, "AUD": 1.53,
    "CHF": 0.89, "USD": 1.0
}

@app.get("/convert")
def convert(amount: float, from_currency: str = "USD", to_currency: str = "EUR"):
    fc = from_currency.upper()
    tc = to_currency.upper()
    if fc not in RATES or tc not in RATES:
        return {"error": f"Unknown currency. Supported: {list(RATES.keys())}"}
    amount_usd = amount / RATES[fc]
    converted = amount_usd * RATES[tc]
    return {
        "original_amount": amount,
        "from_currency": fc,
        "to_currency": tc,
        "converted_amount": round(converted, 2),
        "rate_used": round(RATES[tc] / RATES[fc], 4)
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=3004)