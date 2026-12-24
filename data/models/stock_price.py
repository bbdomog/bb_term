from decimal import Decimal
from pydantic import BaseModel, field_validator, ValidationError,ConfigDict


def is_positive_integer(value:int) -> None:
    if value <= 0:
        raise ValueError("Value must be a positive integer.")

def is_positive_decimal(value:Decimal) -> None:
    if value <= 0:
        raise ValueError("Value must be a positive decimal.")

class StockPrice(BaseModel):
    model_config = ConfigDict(extra="forbid")
    symbol: str
    close: Decimal  
    volume: int

    @field_validator("close")
    @classmethod
    def validate_close(cls, value:Decimal):
        is_positive_decimal(value)
        return value

    @field_validator("volume")
    @classmethod
    def validate_volume(cls, value:int):
        is_positive_integer(value)
        return value
try:
    stock_invalid = StockPrice(
        symbol="AAPL",
        close="-255.45",
        volume="1500"
    )
except ValidationError as e:
    print(f"Validation error: {e}")
    print("Invalid stock data")


stocks = [
        {"symbol": "AAPL", "close": "255.45", "volume": "1500"},
        {"symbol": "MSFT", "close": "-420.50", "volume": "2000"},
        {"symbol": "NVDA", "close": "135.20", "volume": "3000"},
        {"symbol": "TSLA", "close": "450.25", "volume": "5000", "currency": "USD"}
]
valid_stocks = []
invalid_stocks = []

for stock_data in stocks:
    try:
        stock = StockPrice(**stock_data)
        print(f"Valid stock data: {stock}")
        valid_stocks.append(stock)
    except ValidationError as e:
        print(f"Validation error for {stock_data['symbol']}: {e}")
        invalid_stocks.append(stock_data)
        print("Invalid stock data")
print(f"Valid stocks: {len(valid_stocks)}")
print(f"Invalid stocks: {len(invalid_stocks)}")