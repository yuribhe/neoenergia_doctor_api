from app.dominio.entidades.conta import Conta

class CriarConta:
    def executar(self, titular: str, saldo_inicial: float) -> Conta:
        return Conta(titular=titular, saldo=saldo_inicial)
