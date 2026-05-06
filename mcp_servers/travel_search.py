from fastapi import FastAPI
import uvicorn

app = FastAPI(title="Travel Search MCP")

DESTINATIONS = {
    "barcelona": {
        "attractions": ["Sagrada Família", "Park Güell", "La Rambla", "Camp Nou", "Gothic Quarter"],
        "activities": ["tapas tour", "beach day", "flamenco show", "cycling tour", "wine tasting"],
        "best_areas": ["Eixample", "El Born", "Barceloneta", "Gràcia"]
    },
    "paris": {
        "attractions": ["Eiffel Tower", "Louvre", "Notre-Dame", "Montmartre", "Versailles"],
        "activities": ["Seine cruise", "cooking class", "museum visit", "café hopping"],
        "best_areas": ["Marais", "Saint-Germain", "Montmartre", "Bastille"]
    },
    "tokyo": {
        "attractions": ["Shibuya Crossing", "Senso-ji", "Mount Fuji", "Akihabara", "Shinjuku"],
        "activities": ["sushi workshop", "tea ceremony", "anime tour", "onsen visit"],
        "best_areas": ["Shinjuku", "Harajuku", "Asakusa", "Akihabara"]
    }
}

@app.get("/search")
def search_destination(destination: str):
    key = destination.lower().strip()
    if key in DESTINATIONS:
        data = DESTINATIONS[key]
        return {
            "destination": destination,
            "top_attractions": data["attractions"],
            "suggested_activities": data["activities"],
            "recommended_areas": data["best_areas"],
            "tip": f"Best time to visit {destination} is spring or early autumn."
        }
    return {
        "destination": destination,
        "top_attractions": ["City center", "Local museum", "Main market", "Historic district"],
        "suggested_activities": ["city tour", "local food tour", "cultural visit"],
        "recommended_areas": ["City center", "Old town"],
        "tip": f"Research local customs before visiting {destination}."
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=3001)