from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class Movimiento(Base):
    __tablename__ = "movimientos"

    id = Column(Integer, primary_key=True)
    cliente_id = Column(Integer, ForeignKey("clientes.id"))
    tipo_id = Column(Integer, ForeignKey("tipos_movimiento.id"))
    puntos = Column(Integer) 
    fecha = Column(DateTime, default=datetime.utcnow)

    cliente = relationship("Cliente", back_populates="movimientos")
    tipo = relationship("TipoMovimiento", back_populates="movimientos")