from typing import List, Optional

from pydantic import BaseModel


class KPIAlarmes(BaseModel):
    """KPIs de alarmes"""

    total_falhas: int
    mtbf: float  # Tempo Médio Entre Falhas (horas)
    mttr: float  # Tempo Médio de Reparo (horas)
    disponibilidade: float  # Percentual
    perda_total: float  # kWh


class AlarmeItem(BaseModel):
    """Item de alarme individual"""

    id: str
    descricao: str
    data_inicio: str
    data_fim: str
    duracao_horas: float
    energia_perdida: float
    macrogrupo: str
    severidade: str  # "crítico", "alto", "médio", "baixo"


class DadoGrafico(BaseModel):
    """Dados para gráficos genéricos"""

    labels: List[str]
    values: List[float]
    percentual_acumulado: Optional[List[float]] = None


class AlarmesAnaliseResponse(BaseModel):
    """Response completo da análise de alarmes"""

    kpis: KPIAlarmes

    # Dados para gráficos Pareto
    pareto_duracao: DadoGrafico
    pareto_energia: DadoGrafico

    # Dados para gráfico de histórico
    historico: DadoGrafico

    # Lista de alarmes detalhados
    alarmes: List[AlarmeItem]

    # Dados de risco (frequência vs duração)
    matriz_risco: List[dict]


class ListaAtivosResponse(BaseModel):
    """Lista de ativos disponíveis"""

    solar: List[dict]  # [{"label": "P001_ZINV1", "value": "P001_ZINV1"}, ...]
    eolica: List[dict]


class ListaProjetosResponse(BaseModel):
    """Lista de projetos disponíveis"""

    solar: List[dict]  # [{"label": "Projeto Solar 1", "value": "projeto_solar_1"}, ...]
    eolica: List[dict]
