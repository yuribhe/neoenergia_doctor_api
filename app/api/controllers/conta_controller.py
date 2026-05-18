from app.api.requests.criar_conta_request import CriarContaRequest
from fastapi import APIRouter

router = APIRouter(prefix="/contas", tags=["Contas"])


@router.post("/")
def criar_conta(request: CriarContaRequest):
    return {
        "mensagem": "Conta criada com sucesso",
        "titular": request.titular,
        "saldo": request.saldo_inicial,
    }
