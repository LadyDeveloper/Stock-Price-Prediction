from datetime import date
from typing import Annotated

from pydantic import BaseModel, Field, field_validator


class StockItems(BaseModel):
    id: Annotated[int, Field(gt=0)] = None
    current_price: Annotated[float, Field(gt=0)]
    symbol: Annotated[str, Field(min_length=1, max_length=15)]
    last_updated: date
    sector: Annotated[str, Field(min_length=5, max_length=50)]

    @field_validator("symbol")
    @classmethod
    def uppercase_symbol(cls, value: str) -> str:
        return value.upper()

