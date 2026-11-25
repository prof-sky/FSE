# export_spec.py
import json
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Video-Analyse API", version="1.0.0")

class Erkennung(BaseModel):
    kamera: int
    score: float = Field(..., ge=0.0, le=1.0)

@app.post("/erkennungen", status_code=201)
def erstelle(daten: Erkennung):
    return {"status": "ok"}

# Spezifikation ohne Server generieren und als Datei speichern
with open("openapi.json", "w", encoding="utf-8") as f:
    json.dump(app.openapi(), f, indent=2)

print("openapi.json wurde erfolgreich erstellt.")