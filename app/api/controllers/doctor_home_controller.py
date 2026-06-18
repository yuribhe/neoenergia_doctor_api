from datetime import datetime

import numpy as np
from fastapi import APIRouter, Query

from app.api.utils.chart_generator import (
    gerar_curtailment_projeto,
    gerar_mapa_ativos,
    gerar_qualidade_projeto,
    gerar_ranking_complexo,
)

router = APIRouter(prefix="/doctor-home", tags=["Doctor Home"])


MESES = {
    1: "Janeiro",
    2: "Fevereiro",
    3: "Marco",
    4: "Abril",
    5: "Maio",
    6: "Junho",
    7: "Julho",
    8: "Agosto",
    9: "Setembro",
    10: "Outubro",
    11: "Novembro",
    12: "Dezembro",
}


@router.get("/dashboard")
def obter_dashboard_home(
    ano: int = Query(default=datetime.now().year, ge=2020, le=2035),
    mes: int = Query(default=max(1, datetime.now().month - 1), ge=1, le=12),
):
    seed = ano * 100 + mes
    rng = np.random.default_rng(seed)

    month_label = MESES.get(mes, "Mes")

    points = []
    for idx in range(18):
        points.append(
            {
                "name": f"P{idx + 1}",
                "lat": float(rng.uniform(-16.5, -10.2)),
                "lon": float(rng.uniform(-49.8, -39.4)),
            }
        )

    ranking_labels = [
        "ARIZ1",
        "MEL2",
        "CAETITE",
        "LAGO1",
        "CANOA",
        "RFOGO",
        "LUZIA",
        "CALANGO",
        "CHAFARIZ",
    ]
    ranking_values = np.round(rng.uniform(84.5, 108.0, len(ranking_labels)), 2).tolist()

    quality_projects = [
        "ARIZ1",
        "CA245",
        "CAETI",
        "CAL13",
        "CANOA",
        "CHNOR",
        "CHSU2",
        "LAGO1",
        "LUZIA",
        "MEL2",
    ]
    quality_values = np.round(
        rng.uniform(52.0, 97.0, len(quality_projects)), 1
    ).tolist()

    curtailment_labels = ["LUZIA", "CALANGO", "OITIS", "CHAFARIZ", "CAETITE"]
    curtailment_values = np.round(
        rng.uniform(1.2, 58.0, len(curtailment_labels)), 2
    ).tolist()

    top_eolicos = [
        {
            "posicao": idx + 1,
            "ativo": f"A{idx + 1:02d}-CAL{idx + 1:02d}",
            "score": float(np.round(rng.uniform(-8.5, 15.0), 2)),
            "perda_mwh": float(np.round(rng.uniform(180.0, 1420.0), 3)),
            "duracao_h": float(np.round(rng.uniform(120.0, 780.0), 3)),
            "causas": "Falha Material, Corretivo, Rearme Remoto",
        }
        for idx in range(5)
    ]

    top_solares = [
        {
            "posicao": idx + 1,
            "ativo": f"L{idx + 2:02d}-PB-{idx + 1}",
            "score": float(np.round(rng.uniform(75.0, 84.5), 2)),
            "perda_mwh": float(np.round(rng.uniform(0.0, 9.6), 4)),
            "duracao_h": float(np.round(rng.uniform(0.0, 9.2), 4)),
            "causas": "Paradas por corretivo inversor, Campo Solar",
        }
        for idx in range(5)
    ]

    mapa_img = gerar_mapa_ativos(
        points, f"Performance dos Ativos ({month_label}/{ano})"
    )
    ranking_img = gerar_ranking_complexo(
        ranking_labels,
        ranking_values,
        f"Ranking por Complexo ({month_label}/{ano})",
    )
    qualidade_img = gerar_qualidade_projeto(
        [
            {"projeto": proj, "score": val}
            for proj, val in zip(quality_projects, quality_values)
        ],
        f"Qualidade de Dados por Projeto ({month_label}/{ano})",
    )
    curtailment_img = gerar_curtailment_projeto(
        curtailment_labels,
        curtailment_values,
        f"Curtailment ONS por Projeto ({month_label}/{ano})",
    )

    return {
        "ano": ano,
        "mes": mes,
        "mes_label": month_label,
        "anos_disponiveis": [2024, 2025, 2026],
        "meses_disponiveis": [
            {"value": key, "label": value} for key, value in MESES.items()
        ],
        "charts": {
            "performance": f"data:image/png;base64,{mapa_img}",
            "ranking": f"data:image/png;base64,{ranking_img}",
            "qualidade": f"data:image/png;base64,{qualidade_img}",
            "curtailment": f"data:image/png;base64,{curtailment_img}",
        },
        "top_ofensores_eolicos": top_eolicos,
        "top_ofensores_solares": top_solares,
    }
