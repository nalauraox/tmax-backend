from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def home():
    return {"message": "API está rodando com sucesso 🚀"}
