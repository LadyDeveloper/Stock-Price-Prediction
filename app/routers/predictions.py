from fastapi import APIRouter
from starlette.exceptions import HTTPException

from app.models.Predictions import PredictionResponse
from app.routers.stocks import stock_database

router = APIRouter(
    prefix="/predictions",
    tags=["predictions"]
)

#Mock stock prediction
def get_prediction(stock_symbol: str, days_ahead: int):
    #This is a mock function that simulates stock price prediction
    base_price = {
        "AAPL": 150.00,
        "GOOGL": 2800.00,
        "MSFT": 300.00
    }.get(stock_symbol.upper(), 100.00)  # Default base price if symbol not found

    #Simple linear growth model for demonstration
    predicted_price = base_price * (1 + 0.01 * days_ahead)
    return round(predicted_price, 2)

@router.post("/", response_model=PredictionResponse)
async def make_prediction(symbol: str = "MSFT", days_to_predict: int = 1):
    for stock in stock_database.values():
        if stock.symbol == symbol.upper():
            predicted_price = get_prediction(symbol, days_to_predict)
            return PredictionResponse(
                symbol=symbol,
                predicted_price=predicted_price
            )
    raise HTTPException(status_code=404, detail="Stock symbol not found")

