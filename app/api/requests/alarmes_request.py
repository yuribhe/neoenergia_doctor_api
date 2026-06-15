from datetime import datetime
from typing import Literal

from pydantic import BaseModel


class FiltroAlarmesRequest(BaseModel):
    """Request para filtrar alarmes"""

    tecnologia: Literal["solar", "eolica"]
    visao: Literal["asset", "project"]
    selecao: str  # Nome do ativo ou projeto
    data_inicio: datetime
    data_fim: datetime
