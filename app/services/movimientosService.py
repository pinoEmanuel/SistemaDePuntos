from sqlalchemy.orm import Session
from app.models.movimiento import Movimiento
from app.models.cliente import Cliente
from app.models.tipoMovimiento import TipoMovimiento
from app.schemas.movimientos import MovimientoCreate, CanjePuntos

def cargarPuntos(
        db: Session,
        data: MovimientoCreate
) -> Movimiento:
    
    cliente = db.query(Cliente).get(data.cliente_id)
    if not cliente:
        raise ValueError("Cliente no existe")
    
    tipo = db.query(TipoMovimiento)\
        .filter(TipoMovimiento.nombre == data.tipo)\
        .first()
    if not tipo:
        raise ValueError("Tipo no existe")
    
    if not tipo.suma:
        raise ValueError("Tipo no suma")
    
    cliente.saldoPuntos += data.puntos
    
    movimiento = Movimiento(
        cliente_id = data.cliente_id,
        tipo_id = tipo.id,
        puntos = data.puntos
    )

    try: 
        db.add(movimiento)
        db.commit()
        db.refresh(movimiento)
    except Exception:
        db.rollback()
        raise

    return movimiento

def canjearPuntosService(data: CanjePuntos, db: Session):
    cliente = db.query(Cliente).filter(Cliente.id == data.cliente_id).first()

    if not cliente:
        raise ValueError("Cliente no existe")
    
    tipoCanje = db.query(TipoMovimiento).filter(TipoMovimiento.suma == False).first()

    if not tipoCanje:
        raise ValueError("Tipo movimiento no configurado")
    
    if tipoCanje.suma:
        raise ValueError("Tipo canje mal configurado")
    
    if cliente.saldoPuntos < data.puntos:
        raise ValueError("Saldo insuficiente")
    
    cliente.saldoPuntos -= data.puntos

    movimiento = Movimiento(
        cliente_id = cliente.id,
        tipo_id = tipoCanje.id,
        puntos = data.puntos
    )

    try:
        db.add(movimiento)
        db.commit()
        db.refresh(movimiento)
    except Exception:
        db.rollback()
        raise

    return {
        "mensaje": "Canje realizado correctamente",
        "saldo actual": cliente.saldoPuntos
    }