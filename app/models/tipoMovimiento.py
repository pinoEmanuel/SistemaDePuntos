from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship
from app.core.database import Base

class TipoMovimiento(Base):
    __tablename__ = "tipos_movimiento"

    id = Column(Integer, primary_key=True)
    nombre = Column(String, unique=True)
    suma = Column(Boolean, nullable=False)

    movimientos = relationship("Movimiento", back_populates="tipo")