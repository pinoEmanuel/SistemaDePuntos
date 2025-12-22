from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.usuario import Usuario
from app.core.security import verifyPassword, crearAccesoToken

def loginService(data, db: Session):
    usuario = db.query(Usuario).filter(
        Usuario.email == data.email,
        Usuario.activo == True
    ).first()

    if not usuario or not verifyPassword(data.password, usuario.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales invalidas"
        )
    
    token = crearAccesoToken({"sub": usuario.email,
                              "rol": usuario.rol})

    return {
        "Acceso token": token,
        "Tipo token": "bearer"
    }