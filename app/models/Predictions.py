from typing import Annotated

from pydantic import BaseModel, Field


class PredictionRequest(BaseModel):
    symbol: Annotated[str, Field(min_length=3, max_length=15)]
    days_to_predict: Annotated[int, Field(gt=0)]

class PredictionResponse(BaseModel):
    symbol: Annotated[str, Field(min_length=3, max_length=15)]
    predicted_price: Annotated[float, Field(gt=0)]