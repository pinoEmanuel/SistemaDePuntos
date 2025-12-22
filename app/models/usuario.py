from sqlalchemy import Column, ForeignKey, Integer, String, Boolean
from app.core.database import Base
from sqlalchemy.orm import relationship


class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    rol = Column(String, default="usuario")
    activo = Column(Boolean, default=True)
    clienteId = Column(Integer, ForeignKey("clientes.id"))

    cliente = relationship("Cliente")