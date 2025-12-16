from pydantic import BaseModel, Field

class MovimientoCreate(BaseModel):
    cliente_id: int
    tipo_id: int
    puntos :int = Field(..., gt=0)