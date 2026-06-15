from fastapi import APIRouter

from app.api.requests.alarmes_request import FiltroAlarmesRequest
from app.api.responses.alarmes_response import (
    AlarmesAnaliseResponse,
    DadoGrafico,
    KPIAlarmes,
    ListaAtivosResponse,
    ListaProjetosResponse,
)
from app.application.use_cases.alarmes_use_case import AlarmesUseCase

router = APIRouter(prefix="/alarmes", tags=["Alarmes"])


@router.get("/ativos", response_model=ListaAtivosResponse)
def listar_ativos():
    """
    Lista todos os ativos disponíveis (solar e eólico)
    """
    ativos_solar = AlarmesUseCase.obter_lista_ativos("solar")
    ativos_eolica = AlarmesUseCase.obter_lista_ativos("eolica")

    return ListaAtivosResponse(solar=ativos_solar, eolica=ativos_eolica)


@router.get("/projetos", response_model=ListaProjetosResponse)
def listar_projetos():
    """
    Lista todos os projetos disponíveis (solar e eólico)
    """
    projetos_solar = AlarmesUseCase.obter_lista_projetos("solar")
    projetos_eolica = AlarmesUseCase.obter_lista_projetos("eolica")

    return ListaProjetosResponse(solar=projetos_solar, eolica=projetos_eolica)


@router.post("/analise", response_model=AlarmesAnaliseResponse)
def analisar_alarmes(filtro: FiltroAlarmesRequest):
    """
    Realiza análise de alarmes baseado nos filtros fornecidos

    - **tecnologia**: "solar" ou "eolica"
    - **visao**: "asset" (por ativo) ou "project" (por projeto)
    - **selecao**: Nome do ativo ou projeto
    - **data_inicio**: Data de início da análise
    - **data_fim**: Data de fim da análise

    TODO: Integrar com Oracle e PI System para dados reais
    Atualmente retorna dados mockados para desenvolvimento
    """

    resultado = AlarmesUseCase.analisar_alarmes(
        tecnologia=filtro.tecnologia,
        visao=filtro.visao,
        selecao=filtro.selecao,
        data_inicio=filtro.data_inicio,
        data_fim=filtro.data_fim,
    )

    return AlarmesAnaliseResponse(
        kpis=KPIAlarmes(**resultado["kpis"]),
        pareto_duracao=DadoGrafico(**resultado["pareto_duracao"]),
        pareto_energia=DadoGrafico(**resultado["pareto_energia"]),
        historico=DadoGrafico(**resultado["historico"]),
        alarmes=resultado["alarmes"],
        matriz_risco=resultado["matriz_risco"],
    )
