from fastapi import FastAPI
from api.models.outbound.health_response import HealthResponse

app = FastAPI()

@app.get("/health")
def health():
    return HealthResponse(status="ok")