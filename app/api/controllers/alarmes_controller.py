from fastapi import APIRouter

from app.api.requests.alarmes_request import FiltroAlarmesRequest
from app.api.responses.alarmes_response import (
    AlarmesAnaliseResponse,
    ConsolidadoItem,
    DadoGrafico,
    DetalhadoItem,
    HeatmapData,
    KPIAlarmes,
    ListaAtivosResponse,
    ListaProjetosResponse,
    MatrizRiscoItem,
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
        heatmap=HeatmapData(**resultado["heatmap"]),
        consolidado=[ConsolidadoItem(**item) for item in resultado["consolidado"]],
        detalhado=[DetalhadoItem(**item) for item in resultado["detalhado"]],
        alarmes=resultado["alarmes"],
        matriz_risco=[MatrizRiscoItem(**item) for item in resultado["matriz_risco"]],
    )


@router.post("/graficos/heatmap")
def gerar_heatmap(filtro: FiltroAlarmesRequest):
    """
    Gera heatmap de falhas por dia e hora como imagem base64
    """
    resultado = AlarmesUseCase.analisar_alarmes(
        tecnologia=filtro.tecnologia,
        visao=filtro.visao,
        selecao=filtro.selecao,
        data_inicio=filtro.data_inicio,
        data_fim=filtro.data_fim,
    )

    heatmap = resultado.get("heatmap", {})
    dias = heatmap.get("dias", [])
    horas = heatmap.get("horas", [])
    dados = heatmap.get("dados", [])

    dados_heatmap = []
    for idx_dia, dia in enumerate(dias):
        for idx_hora, hora in enumerate(horas):
            ocorrencias = 0
            if idx_dia < len(dados) and idx_hora < len(dados[idx_dia]):
                ocorrencias = dados[idx_dia][idx_hora]
            dados_heatmap.append({"dia": dia, "hora": hora, "ocorrencias": ocorrencias})

    img_base64 = gerar_heatmap_falhas(dados_heatmap)
    return {"imagem": f"data:image/png;base64,{img_base64}"}


@router.post("/graficos/matriz-risco")
def gerar_matriz_risco_endpoint(filtro: FiltroAlarmesRequest):
    """
    Gera matriz de risco (Frequência vs Duração) como imagem base64
    """
    resultado = AlarmesUseCase.analisar_alarmes(
        tecnologia=filtro.tecnologia,
        visao=filtro.visao,
        selecao=filtro.selecao,
        data_inicio=filtro.data_inicio,
        data_fim=filtro.data_fim,
    )

    dados_risco = resultado.get("matriz_risco", [])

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
