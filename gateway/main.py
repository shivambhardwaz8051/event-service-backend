from fastapi import FastAPI
import requests

app = FastAPI()

SPRING_URL = "http://localhost:8070/events"

@app.get("/")
def home():
    return {"message": "API Gateway Running"}

@app.get("/events")
def get_events():
    try:
        response = requests.get(SPRING_URL)

        return response.json()

    except Exception as e:
        return {"error": str(e)}