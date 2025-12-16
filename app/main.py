from fastapi import FastAPI
from app.routers import clientes
from app.core.database import engine, Base

app = FastAPI(title="Sistema de puntos")


#@app.on_event("startup")
##def startup():
##    Base.metadata.create_all(bind=engine)

app.include_router(clientes.router)