from typing import Literal  # Restringir categorías
from pydantic import BaseModel, Field  # Validar entradas

class MovieInput(BaseModel):
    budget: float = Field(ge=0, description="Presupuesto de la película en dólares")
    runtime: float = Field(gt=0, le=500, description="Duración en minutos")
    release_year: int = Field(ge=1900, le=2030, description="Año de estreno")
    original_language: str = Field(min_length=2, max_length=5, description="Código de idioma original (ej. en, fr, es)")
    main_genre: str = Field(min_length=2, description="Género principal (ej. Drama, Comedy, Action)")
