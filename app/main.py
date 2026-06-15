from fastapi import FastAPI

from app.api.routes import router

app = FastAPI(
    title="D.O.C.T.O.R",
    description="Diagnostic and Optimization Control Tool for Operational Reliability - Análise de desempenho de parques eólicos e solares",
    version="1.0.0"
)

app.include_router(router)


@app.get("/")
def health():
    return {"status": "API DOCTOR funcionando"}
