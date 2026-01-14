

#Setup FastAPI
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse

from app.routers import predictions, stocks

app = FastAPI(
    title="Stock API Project",
    description="An API to retrieve stock prices and make stock predictions.",
    version="1.0.0"
)

#Global exception Handler
@app.exception_handler(HTTPException)
async def custom_http_exception_handler(request: Request, exception: HTTPException):
    return JSONResponse(
        status_code=exception.status_code,
        content={"message": f"An error occurred: {exception.detail}"}
    )


app.include_router(predictions.router)
app.include_router(stocks.router)

#Main endpoint
@app.get(path="/")
async def root_endpoint():
    return {"message": "Welcome to the Stock Price Prediction API Project!"}

