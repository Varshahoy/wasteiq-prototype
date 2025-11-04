from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
import random

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"msg": "WasteIQ backend running"}

@app.post("/api/detect")
async def detect(file: UploadFile = File(...)):
    filename = file.filename.lower()
    waste_type = "plastic" if "plastic" in filename else random.choice(["bio", "paper", "glass"])
    return {"waste_type": waste_type, "confidence": round(random.uniform(0.75, 0.95), 2)}

@app.post("/api/route")
def route(points: list[dict]):
    # Mock route ordering (simple reverse for demo)
    return {"optimized_route": list(reversed(points))}
