from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class AssetCreate(BaseModel):
    symbol: str
    name: str
    asset_type: str
    quantity: float
    purchase_price: float
    current_price: float

class AssetResponse(BaseModel):
    id: int
    symbol: str
    name: str
    asset_type: str
    quantity: float
    allocation_percentage: float
    current_price: float
    
    class Config:
        from_attributes = True

class PortfolioCreate(BaseModel):
    name: str
    description: Optional[str] = None
    risk_tolerance: str
    investment_horizon: str
    assets: List[AssetCreate] = []

class PortfolioResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    total_value: float
    risk_tolerance: str
    investment_horizon: str
    assets: List[AssetResponse]
    created_at: datetime
    
    class Config:
        from_attributes = True

class RecommendationResponse(BaseModel):
    id: int
    asset_symbol: str
    asset_name: str
    recommended_allocation: float
    confidence_score: float
    reason: str
    created_at: datetime
    
    class Config:
        from_attributes = True
