from sqlalchemy import Column, Integer, String, Date, Numeric, ForeignKey, UUID
from sqlalchemy.orm import relationship
from database import Base

# We only define what is necessary to read
class FactSale(Base):
    __tablename__ = "fact_sales"

    id = Column(Integer, primary_key=True, index=True)
    date_id = Column(Date, ForeignKey("dim_time.date_id"))
    product_id = Column(UUID, ForeignKey("dim_products.product_id"))
    client_id = Column(UUID, ForeignKey("dim_clients.client_id"))
    quantity = Column(Integer)
    total_revenue = Column(Numeric)

    # Relationships for automatic JOINs
    product = relationship("DimProduct")
    client = relationship("DimClient")
    time = relationship("DimTime")

class DimProduct(Base):
    __tablename__ = "dim_products"
    product_id = Column(UUID, primary_key=True)
    name = Column(String)
    sku = Column(String)

class DimClient(Base):
    __tablename__ = "dim_clients"
    client_id = Column(UUID, primary_key=True)
    full_name = Column(String)
    store_name = Column(String)

class DimTime(Base):
    __tablename__ = "dim_time"
    date_id = Column(Date, primary_key=True)
    day_name = Column(String)
    month_name = Column(String)