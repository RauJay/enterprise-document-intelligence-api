from fastapi import FastAPI
from api.models.health_models import HealthResponse

app = FastAPI()

@app.get("/health")
def health():
    return HealthResponse(status="ok")