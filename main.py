from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models, schemas, crud
from routers import routes
from routers.map_routes import router as navigation_router  # ✔ novo import

# Cria o app
app = FastAPI(title="TMAX API")

# Inclui routers
app.include_router(routes.router)
app.include_router(navigation_router)  # ✔ rota /navigation funcionando

# Cria tabelas
models.Base.metadata.create_all(bind=engine)

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # ou ["http://localhost:5173"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Dependência do banco
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Rotas básicas de usuário
@app.post("/usuarios/", response_model=schemas.Usuario)
def criar_usuario(usuario: schemas.UsuarioCreate, db: Session = Depends(get_db)):
    return crud.criar_usuario(db=db, usuario=usuario)

@app.get("/usuarios/{usuario_id}", response_model=schemas.Usuario)
def buscar_usuario(usuario_id: int, db: Session = Depends(get_db)):
    usuario = crud.buscar_usuario_por_id(db, usuario_id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    return usuario

# Rota de teste
@app.get("/")
def root():
    return {"message": "API TMAX rodando com sucesso 🚀"}
