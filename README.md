# Projeto Molde Banco Comercial

Template de aplicação FastAPI para um projeto de banco comercial com arquitetura básica e integração com Oracle.

## Visão geral

Aplicação com:
- FastAPI como framework web
- Uvicorn como servidor ASGI
- SQLAlchemy para ORM
- oracledb para conexão com banco Oracle
- python-dotenv para carregamento de variáveis de ambiente

## Estrutura principal

- `app/main.py` - ponto de entrada da aplicação FastAPI
- `app/api/v1/rotas.py` - definições de rotas e modelos de requisição
- `app/core/configuracao.py` - leitura das variáveis de ambiente e montagem da string de conexão Oracle
- `requirements.txt` - dependências do projeto
- `.env.example` - exemplo de variáveis de ambiente

## Pré-requisitos

- Python 3.12+
- Oracle Instant Client / driver Oracle compatível (se for usar conexão Oracle local)

## Instalação

1. Clone o repositório ou copie o projeto para sua máquina.
2. Navegue até a pasta raiz do projeto:

```powershell
cd "C:\RepoNeoEnergia\neoenergia_doctor_api"
```

3. Crie um ambiente virtual na raiz (opcional, mas recomendado):

```powershell
py -m venv .venv
```

4. Ative o ambiente virtual:

```powershell
.\.venv\Scripts\Activate.ps1
```

5. Navegue até a pasta do backend:

```powershell
cd backend
```

6. Instale as dependências:

```powershell
py -m pip install -r requirements.txt
```

## Variáveis de ambiente

Copie o arquivo de exemplo e ajuste os valores para o seu ambiente Oracle:

```powershell
copy .env.example .env
```

Edite o `.env` com os valores reais:

- `ORACLE_HOST`
- `ORACLE_PORT`
- `ORACLE_SERVICE`
- `ORACLE_USER`
- `ORACLE_PASSWORD`

## Estrutura de diretórios

A estrutura correta do projeto é:

```
C:\RepoNeoEnergia\neoenergia_doctor_api\
├── .venv/                          (ambiente virtual - criado na raiz)
├── backend/                         (implementação da API)
│   ├── README.md
│   ├── requirements.txt
│   ├── app/
│   ├── start-with-swagger.ps1
│   └── ...
└── ...
```

**Importante:** O `.venv` fica **fora** da pasta `backend`, na raiz do projeto. Quando você estiver dentro de `backend` e precisar ativar a virtual environment, use `..\.venv\Scripts\Activate.ps1`.

## Executando a aplicação

Certifique-se de que o ambiente virtual está ativado (você deve ver `(.venv)` no início do seu prompt do PowerShell).

No PowerShell, execute:

```powershell
py -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

A aplicação ficará disponível em:

- `http://127.0.0.1:8000`
- Documentação automática: `http://127.0.0.1:8000/docs`

### Abrir Swagger automaticamente no start inicial

Se quiser abrir o Swagger no navegador apenas quando o servidor iniciar, use o script:

```powershell
.\start-with-swagger.ps1
```

Ele inicia o Uvicorn em background e abre `http://127.0.0.1:8000/docs` apenas uma vez.

## Comandos rápidos

```powershell
cd "C:\RepoNeoEnergia\neoenergia_doctor_api"
py -m venv .venv
.\.venv\Scripts\Activate.ps1
cd backend
py -m pip install -r requirements.txt
copy .env.example .env
py -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## API disponível

### Saúde da aplicação

- `GET /`
- Retorna:
  - `{"status": "API funcionando"}`

### Criar conta

- `POST /api/v1/contas`
- Corpo JSON de exemplo:

```json
{
  "titular": "João Silva",
  "saldo_inicial": 1000.0
}
```

- Retorno esperado:

```json
{
  "mensagem": "Conta criada com sucesso",
  "titular": "João Silva",
  "saldo": 1000.0
}
```

## Observações

- A implementação atual de `POST /api/v1/contas` retorna uma resposta simulada. Para integração real, complete a camada de domínio e persistência.
- Se `py` estiver funcionando no PowerShell, use `py` para executar comandos Python e instalar pacotes.
- Se preferir usar `python` diretamente, adicione o executável Python ao `PATH` do Windows.

---

Projeto gerado para documentar a execução e os endpoints disponíveis no template FastAPI.
