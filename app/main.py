from fastapi import FastAPI
from app.routers import clientes
from sqlalchemy.orm import Session
from app.core.database import engine, Base, SessionLocal
from app.routers import movimientos
from app.models import cliente, movimiento, tipoMovimiento
from app.models.tipoMovimiento import TipoMovimiento
from app.routers import auth

app = FastAPI(title="Sistema de puntos")

def seed_tipos():
    db: Session = SessionLocal()

    if not db.query(TipoMovimiento).first():
        db.add_all([
            TipoMovimiento(nombre="carga", suma=True),
            TipoMovimiento(nombre="canje", suma=False),
        ])
        db.commit()
    db.close()


#@app.on_event("startup")
##def startup():
Base.metadata.create_all(bind=engine)

seed_tipos()

app.include_router(clientes.router)
app.include_router(movimientos.router)
app.include_router(auth.router)