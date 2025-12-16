from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.movimientos import MovimientoCreate
from app.services.movimientosService import cargarPuntos

router = APIRouter(
    prefix="/movimientos",
    tags=["Movimientos"]
)

@router.post("/cargar", status_code=status.HTTP_201_CREATED)
def cargarPuntosEndPoint(data: MovimientoCreate, db: Session = Depends(get_db)):
    try:
        return cargarPuntos(db, data)
    except ValueError as e:
        errores = {
            "Cliente no existe": "Cliente no encontrado",
            "Tipo no existe": "Tipo de movimiento invalido",
            "Tipo no suma": "El tipo de movimiento no suma puntos"
        }
        raise HTTPException(
            status_code=400,
            detail=errores.get(str(e), "Error al cargar puntos")
        )