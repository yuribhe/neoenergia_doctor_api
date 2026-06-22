"""
Use case para análise de alarmes
TODO: Integrar com banco de dados Oracle e PI System quando configurados
"""

import random
from datetime import datetime
from typing import List, Tuple


class AlarmesUseCase:
    """Use case para operações de alarmes"""

    @staticmethod
    def obter_lista_ativos(tecnologia: str) -> List[dict]:
        """
        Obtém lista de ativos para uma tecnologia
        TODO: Substituir por consulta ao Oracle quando disponível
        """
        if tecnologia == "solar":
            return [
                {"label": "P001_ZINV1", "value": "P001_ZINV1"},
                {"label": "P001_ZINV2", "value": "P001_ZINV2"},
                {"label": "P002_ZINV1", "value": "P002_ZINV1"},
                {"label": "P003_ZINV1", "value": "P003_ZINV1"},
            ]
        else:  # eolica
            return [
                {"label": "AER_001", "value": "AER_001"},
                {"label": "AER_002", "value": "AER_002"},
                {"label": "AER_003", "value": "AER_003"},
                {"label": "AER_004", "value": "AER_004"},
            ]

    @staticmethod
    def obter_lista_projetos(tecnologia: str) -> List[dict]:
        """
        Obtém lista de projetos para uma tecnologia
        TODO: Substituir por consulta ao Oracle quando disponível
        """
        if tecnologia == "solar":
            return [
                {"label": "Projeto Solar Bahia", "value": "proj_solar_ba"},
                {"label": "Projeto Solar Pernambuco", "value": "proj_solar_pe"},
                {
                    "label": "Projeto Solar Rio Grande do Norte",
                    "value": "proj_solar_rn",
                },
            ]
        else:  # eolica
            return [
                {"label": "Parque Eólico Serra Azul", "value": "parque_eo_serra_azul"},
                {
                    "label": "Parque Eólico Ventos do Nordeste",
                    "value": "parque_eo_ventos",
                },
                {"label": "Parque Eólico Alto Vento", "value": "parque_eo_alto_vento"},
            ]

    @staticmethod
    def analisar_alarmes(
        tecnologia: str,
        visao: str,
        selecao: str,
        data_inicio: datetime,
        data_fim: datetime,
    ) -> dict:
        """
        Realiza análise de alarmes com dados mockados
        TODO: Integrar com Oracle para dados reais

        Retorna dados estruturados com:
        - KPIs (total_falhas, MTBF, MTTR, disponibilidade, perda_total)
        - Gráficos Pareto (por duração e energia)
        - Histórico de perdas
        - Lista de alarmes detalhados
        - Matriz de risco
        """

        # Gerar dados mockados baseados no período
        dias_periodo = (data_fim - data_inicio).days

        # Simular quantidade de alarmes baseado no período
        num_alarmes = max(5, dias_periodo // 2)

        # KPIs
        total_falhas = num_alarmes
        duracao_total = random.uniform(100, 500)  # horas
        horas_total_periodo = dias_periodo * 24
        horas_operacao = max(0, horas_total_periodo - duracao_total)

        mttr = duracao_total / total_falhas if total_falhas > 0 else 0
        mtbf = (
            horas_operacao / total_falhas if total_falhas > 0 else horas_total_periodo
        )
        disponibilidade = (
            (horas_operacao / horas_total_periodo * 100)
            if horas_total_periodo > 0
            else 0
        )
        perda_total = random.uniform(1000, 5000)  # kWh

        # Gerar alarmes
        macrogrupos = ["Inversor", "Trafo", "Cabeamento", "Controlador", "Sensor"]
        severidades = ["crítico", "alto", "médio", "baixo"]
        descricoes = [
            "Falha no inversor",
            "Temperatura elevada",
            "Isolamento deficiente",
            "Queda de tensão",
            "Falha de comunicação",
            "Problema no MPPT",
            "Fusível queimado",
        ]

        alarmes_lista = []
        for i in range(num_alarmes):
            alarmes_lista.append(
                {
                    "id": f"ALARM_{i+1:04d}",
                    "descricao": random.choice(descricoes),
                    "data_inicio": (
                        data_inicio.isoformat()
                        if isinstance(data_inicio, datetime)
                        else str(data_inicio)
                    ),
                    "data_fim": (
                        data_fim.isoformat()
                        if isinstance(data_fim, datetime)
                        else str(data_fim)
                    ),
                    "duracao_horas": round(random.uniform(1, 48), 2),
                    "energia_perdida": round(random.uniform(10, 500), 2),
                    "macrogrupo": random.choice(macrogrupos),
                    "severidade": random.choice(severidades),
                }
            )

        # Pareto Duração
        macrogrupo_duracao = {}
        for alarme in alarmes_lista:
            mg = alarme["macrogrupo"]
            macrogrupo_duracao[mg] = (
                macrogrupo_duracao.get(mg, 0) + alarme["duracao_horas"]
            )

        sorted_duracao = sorted(
            macrogrupo_duracao.items(), key=lambda x: x[1], reverse=True
        )
        labels_duracao = [item[0] for item in sorted_duracao[:10]]
        values_duracao = [item[1] for item in sorted_duracao[:10]]
        acumulado_duracao = []
        soma = 0
        total = sum(values_duracao)
        for v in values_duracao:
            soma += v
            acumulado_duracao.append((soma / total * 100) if total > 0 else 0)

        # Pareto Energia
        macrogrupo_energia = {}
        for alarme in alarmes_lista:
            mg = alarme["macrogrupo"]
            macrogrupo_energia[mg] = (
                macrogrupo_energia.get(mg, 0) + alarme["energia_perdida"]
            )

        sorted_energia = sorted(
            macrogrupo_energia.items(), key=lambda x: x[1], reverse=True
        )
        labels_energia = [item[0] for item in sorted_energia[:10]]
        values_energia = [item[1] for item in sorted_energia[:10]]
        acumulado_energia = []
        soma = 0
        total = sum(values_energia)
        for v in values_energia:
            soma += v
            acumulado_energia.append((soma / total * 100) if total > 0 else 0)

        # Histórico (semanas)
        semanas = 4
        historico_labels = [f"Semana {i+1}" for i in range(semanas)]
        historico_values = [random.uniform(5, 20) for _ in range(semanas)]

        # Matriz de Risco (frequência vs duração)
        matriz_risco = []
        for alarme in alarmes_lista[:5]:  # Top 5 para simplificar
            matriz_risco.append(
                {
                    "descricao": alarme["descricao"],
                    "frequencia": random.randint(1, 10),
                    "duracao_media": alarme["duracao_horas"],
                    "perda_total": alarme["energia_perdida"],
                }
            )

        # Heatmap (7 dias x 24 horas)
        heatmap = {
            "dias": [
                "Monday",
                "Tuesday",
                "Wednesday",
                "Thursday",
                "Friday",
                "Saturday",
                "Sunday",
            ],
            "horas": list(range(24)),
            "dados": [[random.randint(0, 2) for _ in range(24)] for _ in range(7)],
        }

        # Consolidado por macrogrupo
        consolidado = []
        for idx, (macrogrupo, total_duracao) in enumerate(sorted_duracao[:10], start=1):
            energia_macro = macrogrupo_energia.get(macrogrupo, 0)
            qtd = len([a for a in alarmes_lista if a["macrogrupo"] == macrogrupo])
            consolidado.append(
                {
                    "macrogrupo": macrogrupo,
                    "cod_cause": str(idx),
                    "caracterizacao": f"Ocorrencias de {macrogrupo}",
                    "qtd_ocorrencias": qtd,
                    "duracao_total_h": round(total_duracao, 4),
                    "energia_perdida_total": round(energia_macro, 2),
                }
            )

        # Detalhado para tabela
        detalhado = []
        for alarme in alarmes_lista:
            detalhado.append(
                {
                    "id": alarme["id"],
                    "data_inicio": alarme["data_inicio"],
                    "data_fim": alarme["data_fim"],
                    "descricao": alarme["descricao"],
                    "duracao": alarme["duracao_horas"],
                    "perda": alarme["energia_perdida"],
                    "macrogrupo": alarme["macrogrupo"],
                    "severidade": alarme["severidade"],
                }
            )

        return {
            "kpis": {
                "total_falhas": total_falhas,
                "mtbf": round(mtbf, 2),
                "mttr": round(mttr, 2),
                "disponibilidade": round(disponibilidade, 2),
                "perda_total": round(perda_total, 2),
            },
            "pareto_duracao": {
                "labels": labels_duracao,
                "values": [round(v, 2) for v in values_duracao],
                "percentual_acumulado": [round(p, 2) for p in acumulado_duracao],
            },
            "pareto_energia": {
                "labels": labels_energia,
                "values": [round(v, 2) for v in values_energia],
                "percentual_acumulado": [round(p, 2) for p in acumulado_energia],
            },
            "historico": {
                "labels": historico_labels,
                "values": [round(v, 2) for v in historico_values],
            },
            "heatmap": heatmap,
            "consolidado": consolidado,
            "detalhado": detalhado,
            "alarmes": alarmes_lista,
            "matriz_risco": matriz_risco,
        }
