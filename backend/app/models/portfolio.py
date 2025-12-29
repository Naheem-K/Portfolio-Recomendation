from sqlalchemy import Column, Integer, String, Float, DateTime, Text
from datetime import datetime
from app.database.connection import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, index=True)
    email = Column(String(100), unique=True, index=True)
    password_hash = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow)

class Portfolio(Base):
    __tablename__ = "portfolios"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, index=True)
    name = Column(String(200))
    description = Column(Text)
    total_value = Column(Float)
    risk_tolerance = Column(String(50))  # low, medium, high
    investment_horizon = Column(String(50))  # short, medium, long
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class Asset(Base):
    __tablename__ = "assets"
    
    id = Column(Integer, primary_key=True, index=True)
    portfolio_id = Column(Integer, index=True)
    symbol = Column(String(20))  # AAPL, MSFT, etc.
    name = Column(String(200))
    asset_type = Column(String(50))  # stock, bond, crypto, etc.
    quantity = Column(Float)
    purchase_price = Column(Float)
    current_price = Column(Float)
    allocation_percentage = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)

class Recommendation(Base):
    __tablename__ = "recommendations"
    
    id = Column(Integer, primary_key=True, index=True)
    portfolio_id = Column(Integer, index=True)
    asset_symbol = Column(String(20))
    asset_name = Column(String(200))
    recommended_allocation = Column(Float)
    confidence_score = Column(Float)
    reason = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
