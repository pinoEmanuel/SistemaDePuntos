from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.auth import requireAdmin, requireUser
from app.models.usuario import Usuario
from app.schemas.movimientos import MovimientoCreate, CanjePuntos
from app.services.movimientosService import cargarPuntos, canjearPuntosService

router = APIRouter(
    prefix="/movimientos",
    tags=["Movimientos"]
)

@router.post("/cargar", status_code=status.HTTP_201_CREATED)
def cargarPuntosEndPoint(data: MovimientoCreate, db: Session = Depends(get_db), _ = Depends(requireAdmin)):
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
    
@router.post("/canjear", status_code=status.HTTP_201_CREATED)
def canjearPuntos(data: CanjePuntos, db: Session = Depends(get_db), user: Usuario = Depends(requireUser)):

    
    if user.rol != "admin" and user.clienteId != data.cliente_id:
        raise HTTPException(
            status_code=403,
            detail="No autorizado"
        )
    try:
        return canjearPuntosService(data, db)
    except ValueError as e:
        errores = {
            "Cliente no existe": "Cliente no existe",
            "Tipo movimiento no configurado": "Tipo movimiento no configurado",
            "Tipo canje mal configurado": "Tipo canje mal configurado",
            "Saldo insuficiente": "Saldo insuficiente"
        }
        raise HTTPException(
            status_code=400,
            detail=errores.get(str(e), "Error al descontar puntos")
        )

