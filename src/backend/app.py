from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Health(BaseModel):
    status: str

@app.get("/health")
async def health():
    return {"status": "ok"}
