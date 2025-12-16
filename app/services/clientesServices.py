from sqlalchemy.orm import Session
from app.models.cliente import Cliente
from app.schemas.clientes import ClienteCreate

def crearCliente(
        db: Session, 
        clienteData: ClienteCreate
) -> Cliente:
    
    existe = db.query(Cliente).filter(
        Cliente.email == clienteData.email
    ).first()

    if existe:
        raise ValueError("Email duplicado")
    
    nuevoCliente = Cliente(**clienteData.model_dump())
    db.add(nuevoCliente)
    db.commit()
    db.refresh(nuevoCliente)

    return nuevoCliente

def listarClientes(db:Session) -> list[Cliente]:
    return db.query(Cliente).all()