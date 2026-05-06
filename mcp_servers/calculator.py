from fastapi import FastAPI
import uvicorn

app = FastAPI(title="Calculator MCP")

@app.get("/calculate")
def calculate(expression: str):
    try:
        allowed = set("0123456789+-*/(). ")
        if not all(c in allowed for c in expression):
            return {"error": "Invalid characters in expression"}
        result = eval(expression)
        return {"expression": expression, "result": round(float(result), 4)}
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=3005)