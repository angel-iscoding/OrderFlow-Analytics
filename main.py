from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List
import models, schemas
from database import get_db

app = FastAPI(title="OrderFlow Analytics API")

@app.get("/")
def read_root():
    return {"status": "ok", "service": "OrderFlow Analytics"}

# Endpoint 1: Obtener listado de ventas detallado
@app.get("/sales", response_model=List[schemas.SaleResponse])
def get_sales(limit: int = 100, db: Session = Depends(get_db)):
    """Returns the latest sales data enriched with product and customer names"""
    sales = db.query(models.FactSale)\
        .order_by(models.FactSale.date_id.desc())\
        .limit(limit)\
        .all()
    
    # Mapeo manual simple para ajustar al Schema
    return [
        schemas.SaleResponse(
            date=s.time.date_id,
            product_name=s.product.name,
            client_name=s.client.full_name,
            store_name=s.client.store_name,
            quantity=s.quantity,
            total_revenue=s.total_revenue
        ) for s in sales
    ]

# Endpoint 2: KPI Dashboard (Ventas por día)
@app.get("/metrics/daily", response_model=List[schemas.DailyMetric])
def get_daily_metrics(db: Session = Depends(get_db)):
    """Group sales by day for graphs"""
    results = db.query(
        models.FactSale.date_id,
        func.sum(models.FactSale.total_revenue).label("total"),
        func.count(models.FactSale.id).label("count")
    ).group_by(models.FactSale.date_id)\
    .order_by(models.FactSale.date_id.desc())\
    .limit(30).all()

    return [
        schemas.DailyMetric(
            date=row.date_id,
            total_sales=row.total,
            transaction_count=row.count
        ) for row in results
    ]