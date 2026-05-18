from pydantic import BaseModel


class CriarContaRequest(BaseModel):
    titular: str
    saldo_inicial: float
