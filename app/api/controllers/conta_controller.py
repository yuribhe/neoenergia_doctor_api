from fastapi import APIRouter

from app.api.requests.criar_conta_request import CriarContaRequest

router = APIRouter(prefix="/contas", tags=["Contas"])


@router.post("/")
def criar_conta(request: CriarContaRequest):
    # TODO: Implementar lógica real de criação de conta quando necessário
    # Este endpoint é mantido apenas para compatibilidade
    return {
        "mensagem": "Conta criada com sucesso",
        "titular": request.titular,
        "saldo": request.saldo_inicial,
    }
