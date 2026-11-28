from pathlib import Path  # Rutas portables
import joblib  # Leer pipeline entrenado
import pandas as pd  # Preparar datos
from fastapi import FastAPI  # API web
from fastapi.responses import HTMLResponse  # Formulario HTML
from app.schemas import MovieInput  # Esquema de peliculas

ROOT = Path(__file__).resolve().parent.parent
model = joblib.load(ROOT / "models" / "champion.joblib")

app = FastAPI(title="Movies Success API Versión 2")


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
async def home():
    return (ROOT / "templates" / "index.html").read_text(encoding="utf-8")


@app.post("/predict")
async def predict(movie: MovieInput):
    X = pd.DataFrame([movie.model_dump()])
    prediction = int(model.predict(X)[0])
    probability = float(model.predict_proba(X)[0, 1])
    potential = "Bajo" if probability < 0.30 else "Medio" if probability < 0.70 else "Alto"
    return {
        "prediction": prediction,
        "success_probability": probability,
        "success_level": potential,
    }

