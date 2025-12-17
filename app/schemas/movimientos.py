from pydantic import BaseModel, Field
from datetime import datetime

class MovimientoCreate(BaseModel):
    cliente_id: int
    tipo: str = Field(..., examples=["carga", "canje"])
    puntos :int = Field(..., gt=0)
    descripcion: str | None = None

class MovimientoOut(BaseModel):
    id: int
    cliente_id: int
    tipo: str
    puntos: int
    fecha: datetime

    class Config:
        from_attributes = True

class CanjePuntos(BaseModel):
    cliente_id: int
    tipo: str
    puntos: int = Field(gt=0)
    descripcion: str | None = None