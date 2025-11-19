from pydantic import BaseModel

# ---------------------------------
# Usuário
# ---------------------------------
class UsuarioBase(BaseModel):
    nome: str
    email: str


class UsuarioCreate(UsuarioBase):
    senha: str


class Usuario(UsuarioBase):
    id: int

    class Config:
        from_attributes = True


# ---------------------------------
# (Opcional) Rota / Mapa — caso use o map_routes.py
# ---------------------------------
class RotaBase(BaseModel):
    origem: str
    destino: str


class RotaCreate(RotaBase):
    pass


class Rota(RotaBase):
    id: int
    distancia_km: float
    duracao_min: float

    class Config:
        from_attributes = True
