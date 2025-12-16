from sqlalchemy.orm import Session
from app.models.movimiento import Movimiento
from app.models.cliente import Cliente
from app.models.tipoMovimiento import TipoMovimiento
from app.schemas.movimientos import MovimientoCreate

def cargarPuntos(
        db: Session,
        data: MovimientoCreate
) -> Movimiento:
    
    cliente = db.query(Cliente).get(data.cliente_id)
    if not cliente:
        raise ValueError("Cliente no existe")
    
    tipo = db.query(TipoMovimiento).get(data.tipo_id)
    if not tipo:
        raise ValueError("Tipo no existe")
    
    if not tipo.suma:
        raise ValueError("Tipo no suma")
    
    movimiento = Movimiento(
        cliente_id = data.cliente_id,
        tipo_id = data.tipo_id,
        puntos = data.puntos
    )

    db.add(movimiento)
    db.commit()
    db.refresh(movimiento)

    return movimiento