from fastapi import Depends, HTTPException
from jose import jwt, JWTError
from sqlalchemy.orm import Session

from app.core.security import oauth2_scheme, SECRET_KEY, ALGORITHM
from app.core.database import get_db
from app.models.usuario import Usuario

def obtenerUsuarioActual(token: str = Depends(oauth2_scheme),
                         db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email = payload.get("sub")
        rol = payload.get("rol")

        if email is None or rol is None:
            raise JWTError()
        
    except JWTError:
        raise HTTPException(status_code=401, detail="Token invalido")
    
    usuario = db.query(Usuario).filter(Usuario.email == email).first()

    if not usuario:
        raise HTTPException(status_code=401, detail="Usuario no encontrado")
    
    return usuario

def requireAdmin(user: Usuario = Depends(obtenerUsuarioActual)):
    if user.rol != "admin":
        raise HTTPException(status_code=403, detail="Permisos insuficientes")
    return user

def requireUser(user: Usuario = Depends(obtenerUsuarioActual)):
    return user