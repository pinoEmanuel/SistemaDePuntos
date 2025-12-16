from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.clientes import ClienteCreate, ClienteOut
from app.services.clientesServices import (crearCliente, listarClientes)

router = APIRouter(
    prefix="/clientes",
    tags=["Clientes"]
)

@router.post("/", response_model=ClienteOut, status_code=status.HTTP_201_CREATED)
def crearCLienteEndPoint(cliente: ClienteCreate, db: Session = Depends(get_db)):
    try: 
        return crearCliente(db, cliente)
    except ValueError as e:
        if str(e) == "Email duplicado":
            raise HTTPException(status_code=400, detail="Ya existe cliente con ese mail")
        
@router.get("/", response_model=list[ClienteOut])
def listaClientesEndPoint(db: Session = Depends(get_db)):
    return listarClientes(db)