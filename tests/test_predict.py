from fastapi.testclient import TestClient  # Cliente de pruebas
from app.main import app  # Aplicación

client = TestClient(app)  # Cliente local
SAMPLE = {
    "budget": 50000000,
    "runtime": 135.0,
    "release_year": 2016,
    "original_language": "en",
    "main_genre": "Drama",
}  # Datos válidos de película


def test_predict():  # Probar predicción
    response = client.post("/predict", json=SAMPLE)  # Enviar película
    assert response.status_code == 200  # HTTP correcto
    body = response.json()  # Leer respuesta
    assert body["prediction"] in (0, 1)  # Clase válida
    assert 0 <= body["success_probability"] <= 1  # Probabilidad válida
    assert body["success_level"] in ("Bajo", "Medio", "Alto")  # Banda válida


def test_invalid_input():  # Validación de Pydantic
    response = client.post("/predict", json={**SAMPLE, "budget": -1000})  # Dato inválido
    assert response.status_code == 422  # Rechazo esperado