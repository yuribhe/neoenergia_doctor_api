from fastapi import APIRouter

from app.api.requests.alarmes_request import FiltroAlarmesRequest
from app.api.responses.alarmes_response import (
    AlarmesAnaliseResponse,
    DadoGrafico,
    KPIAlarmes,
    ListaAtivosResponse,
    ListaProjetosResponse,
)
from app.api.utils.chart_generator import (
    gerar_gantt_chart,
    gerar_heatmap_falhas,
    gerar_matriz_risco,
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


@router.post("/graficos/heatmap")
def gerar_heatmap(filtro: FiltroAlarmesRequest):
    """
    Gera heatmap de falhas por dia e hora como imagem base64
    """
    # Dados mockados para demonstração
    dados_heatmap = [
        {"dia": "Monday", "hora": 0, "ocorrencias": 0},
        {"dia": "Monday", "hora": 5, "ocorrencias": 1},
        {"dia": "Monday", "hora": 10, "ocorrencias": 0},
        {"dia": "Monday", "hora": 15, "ocorrencias": 2},
        {"dia": "Monday", "hora": 20, "ocorrencias": 1},
        {"dia": "Tuesday", "hora": 0, "ocorrencias": 1},
        {"dia": "Tuesday", "hora": 5, "ocorrencias": 0},
        {"dia": "Tuesday", "hora": 10, "ocorrencias": 3},
        {"dia": "Tuesday", "hora": 15, "ocorrencias": 1},
        {"dia": "Tuesday", "hora": 20, "ocorrencias": 2},
        {"dia": "Wednesday", "hora": 0, "ocorrencias": 0},
        {"dia": "Wednesday", "hora": 5, "ocorrencias": 0},
        {"dia": "Wednesday", "hora": 10, "ocorrencias": 1},
        {"dia": "Wednesday", "hora": 15, "ocorrencias": 0},
        {"dia": "Wednesday", "hora": 20, "ocorrencias": 0},
        {"dia": "Thursday", "hora": 0, "ocorrencias": 0},
        {"dia": "Thursday", "hora": 5, "ocorrencias": 2},
        {"dia": "Thursday", "hora": 10, "ocorrencias": 1},
        {"dia": "Thursday", "hora": 15, "ocorrencias": 3},
        {"dia": "Thursday", "hora": 20, "ocorrencias": 2},
        {"dia": "Friday", "hora": 0, "ocorrencias": 1},
        {"dia": "Friday", "hora": 5, "ocorrencias": 0},
        {"dia": "Friday", "hora": 10, "ocorrencias": 2},
        {"dia": "Friday", "hora": 15, "ocorrencias": 1},
        {"dia": "Friday", "hora": 20, "ocorrencias": 0},
        {"dia": "Saturday", "hora": 0, "ocorrencias": 0},
        {"dia": "Saturday", "hora": 5, "ocorrencias": 1},
        {"dia": "Saturday", "hora": 10, "ocorrencias": 2},
        {"dia": "Saturday", "hora": 15, "ocorrencias": 0},
        {"dia": "Saturday", "hora": 20, "ocorrencias": 1},
        {"dia": "Sunday", "hora": 0, "ocorrencias": 2},
        {"dia": "Sunday", "hora": 5, "ocorrencias": 0},
        {"dia": "Sunday", "hora": 10, "ocorrencias": 1},
        {"dia": "Sunday", "hora": 15, "ocorrencias": 3},
        {"dia": "Sunday", "hora": 20, "ocorrencias": 2},
    ]

    img_base64 = gerar_heatmap_falhas(dados_heatmap)
    return {"imagem": f"data:image/png;base64,{img_base64}"}


@router.post("/graficos/matriz-risco")
def gerar_matriz_risco_endpoint(filtro: FiltroAlarmesRequest):
    """
    Gera matriz de risco (Frequência vs Duração) como imagem base64
    """
    dados_risco = [
        {"frequencia": 1, "duracao": 0.5, "count": 2, "label": "Macrogrupo"},
        {
            "frequencia": 2,
            "duracao": 1.5,
            "count": 1,
            "label": "Sistema de Temperatura / Ventilação",
        },
        {"frequencia": 5, "duracao": 14.2, "count": 3, "label": "Isolamento Fault"},
    ]

    img_base64 = gerar_matriz_risco(dados_risco)
    return {"imagem": f"data:image/png;base64,{img_base64}"}


@router.post("/graficos/gantt")
def gerar_gantt_endpoint(filtro: FiltroAlarmesRequest):
    """
    Gera Gantt chart com timeline de ocorrências como imagem base64
    """
    tasks = [
        {
            "id": "1",
            "name": "SIN ALARMA ASOCIADA",
            "startDate": "Apr 11 2026",
            "endDate": "Apr 29 2026",
            "severity": "low",
        },
        {
            "id": "2",
            "name": "ISOLATION FAULT",
            "startDate": "Apr 22 2026",
            "endDate": "Apr 27 2026",
            "severity": "critical",
        },
    ]

    img_base64 = gerar_gantt_chart(tasks)
    return {"imagem": f"data:image/png;base64,{img_base64}"}
