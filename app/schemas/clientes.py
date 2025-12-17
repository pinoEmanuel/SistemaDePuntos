from pydantic import BaseModel, EmailStr, Field

class ClienteBase(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=100)
    email: EmailStr
    activo: bool = True
    saldoPuntos: int

class ClienteCreate(ClienteBase):
    pass 

class ClienteOut(ClienteBase):
    id: int

    class Config:
        from_attributes = True