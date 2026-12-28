"""Fechas que salen de la API.

Se guardan en UTC sin zona horaria. Si salieran así, el navegador las tomaría como hora
local y en Argentina las mostraría corridas tres horas.
"""
from datetime import datetime, timezone
from typing import Annotated

from pydantic import AfterValidator


def _marcar_utc(valor: datetime) -> datetime:
    return valor if valor.tzinfo else valor.replace(tzinfo=timezone.utc)


UtcDatetime = Annotated[datetime, AfterValidator(_marcar_utc)]
