import os
from dotenv import load_dotenv

load_dotenv()

class Configuracao:
    ORACLE_HOST = os.getenv("ORACLE_HOST")
    ORACLE_PORT = os.getenv("ORACLE_PORT")
    ORACLE_SERVICE = os.getenv("ORACLE_SERVICE")
    ORACLE_USER = os.getenv("ORACLE_USER")
    ORACLE_PASSWORD = os.getenv("ORACLE_PASSWORD")

    @staticmethod
    def string_conexao():
        return f"oracle+oracledb://{Configuracao.ORACLE_USER}:{Configuracao.ORACLE_PASSWORD}@{Configuracao.ORACLE_HOST}:{Configuracao.ORACLE_PORT}/?service_name={Configuracao.ORACLE_SERVICE}"
