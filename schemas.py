from pydantic import BaseModel
from datetime import date

# Exit plan for a sale
class SaleResponse(BaseModel):
    date: date
    product_name: str
    client_name: str
    store_name: str
    quantity: int
    total_revenue: float

    class Config:
        from_attributes = True

# Scheme for grouped metrics
class DailyMetric(BaseModel):
    date: date
    total_sales: float
    transaction_count: int