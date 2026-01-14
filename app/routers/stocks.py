from fastapi import APIRouter
from starlette.exceptions import HTTPException

from app.models.StockItems import StockItems

router = APIRouter(
    prefix="/stocks",
    tags=["stocks"]
)

#Read from Database
stock_database = {
    1: StockItems(
        id=1,
        current_price=150.00,
        symbol="AAPL",
        last_updated="2026-01-13",
        sector="Technology"
    ),
    2: StockItems(
        id=2,
        current_price=2800.00,
        symbol="GOOGL",
        last_updated="2026-01-13",
        sector="Technology"
    ),
    3: StockItems(
        id=3,
        current_price=300.00,
        symbol="MSFT",
        last_updated="2026-01-13",
        sector="Technology"
    )
}

@router.get("/")
async def get_all_stocks():
    return stock_database

@router.get("/{symbol}")
async def get_stock_by_symbol(symbol: str):
    for stock in stock_database.values():
        if stock.symbol == symbol.upper():

            return stock
    raise HTTPException(status_code=404, detail="Stock not found")

@router.get("/sector/{sector_name}")
async def get_stocks_by_sector(sector_name: str):
    result = {id: stock for id, stock in stock_database.items() if stock.sector.lower() == sector_name.lower()}
    if result:
        return result
    raise HTTPException(status_code=404, detail="No stocks found in this sector")

@router.post("/", status_code=201)
async def create_stock(stock: StockItems):
    for existing_stock in stock_database.values():
        if existing_stock.symbol == stock.symbol:
            raise HTTPException(status_code=400, detail="Stock symbol already exists!")

    stock.id = len(stock_database) + 1
    stock_database[stock.id] = stock

    return {
        "message": f"Stock {stock.symbol} created successfully!",
        "inserted_stock": stock
    }

@router.put("/{symbol}/update_sector")
async def update_stock_sector(symbol: str, new_sector: str):
    for stock in stock_database.values():
        if symbol.upper() in stock.symbol:
            stock_database[stock.id].sector = new_sector
            return {
                "message": f"Stock with ID {stock.sector} sector updated successfully!",
                "new_price": new_sector
            }
    raise HTTPException(status_code=404, detail="Stock ID not found")

@router.delete("/{symbol}")
async def delete_stock(symbol: str):
    for stock in stock_database.values():
        if symbol.upper() in stock.symbol:
            deleted_stock = stock_database.pop(stock.id)
            return {
                "message": f"Stock {deleted_stock.symbol} deleted successfully!",
                "deleted_stock": deleted_stock
            }
    raise HTTPException(status_code=404, detail="Stock ID not found")
