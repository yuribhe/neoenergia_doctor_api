from datetime import datetime

from fastapi import APIRouter
from pydantic import BaseModel

from app.api.utils.chart_generator import (
    gerar_boxplot_desvio_strings,
    gerar_heatmap_corrente_strings,
)

router = APIRouter(prefix="/solar", tags=["Solar"])


class SolarGraficoRequest(BaseModel):
    ativo: str
    ano: int | None = None
    mes: int | None = None
    data_inicio: datetime | None = None
    data_fim: datetime | None = None


@router.post("/graficos/corrente-heatmap")
def gerar_corrente_heatmap(_: SolarGraficoRequest):
    strings_labels = [
        "AmpCh02",
        "AmpCh03",
        "AmpCh04",
        "AmpCh05",
        "AmpCh08",
        "AmpCh09",
        "AmpCh10",
        "AmpCh11",
    ]
    horas = list(range(24))

    matriz = []
    for idx_string in range(len(strings_labels)):
        linha = []
        for hora in horas:
            if hora < 6 or hora > 16:
                linha.append(float(3 + (idx_string % 3)))
                continue

            base = 46 + ((hora * 7 + idx_string * 4) % 45)
            linha.append(float(base))
        matriz.append(linha)

    img_base64 = gerar_heatmap_corrente_strings(strings_labels, horas, matriz)
    return {"imagem": f"data:image/png;base64,{img_base64}"}


@router.post("/graficos/desvio-boxplot")
def gerar_desvio_boxplot(_: SolarGraficoRequest):
    strings_labels = [
        "AmpCh02",
        "AmpCh03",
        "AmpCh04",
        "AmpCh05",
        "AmpCh08",
        "AmpCh09",
        "AmpCh10",
        "AmpCh11",
    ]

    desvios = []
    for idx_string in range(len(strings_labels)):
        base = (idx_string - 3) * 0.5
        amostras = [base - 22 + (idx * 1.4) % 17 for idx in range(28)]
        desvios.append(amostras)

    img_base64 = gerar_boxplot_desvio_strings(strings_labels, desvios)
    return {"imagem": f"data:image/png;base64,{img_base64}"}
