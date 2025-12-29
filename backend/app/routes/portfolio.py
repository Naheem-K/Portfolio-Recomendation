from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.models.schemas import PortfolioCreate, PortfolioResponse, AssetResponse
from app.models.portfolio import Portfolio, Asset
from app.database.connection import get_db

router = APIRouter()

@router.post("/create", response_model=PortfolioResponse)
async def create_portfolio(
    portfolio: PortfolioCreate,
    user_id: int,
    db: Session = Depends(get_db)
):
    """Create a new portfolio"""
    # Calculate total value
    total_value = sum(
        asset.quantity * asset.current_price 
        for asset in portfolio.assets
    )
    
    db_portfolio = Portfolio(
        user_id=user_id,
        name=portfolio.name,
        description=portfolio.description,
        total_value=total_value,
        risk_tolerance=portfolio.risk_tolerance,
        investment_horizon=portfolio.investment_horizon
    )
    db.add(db_portfolio)
    db.commit()
    db.refresh(db_portfolio)
    
    # Add assets
    for asset in portfolio.assets:
        allocation = (asset.quantity * asset.current_price) / total_value * 100
        db_asset = Asset(
            portfolio_id=db_portfolio.id,
            symbol=asset.symbol,
            name=asset.name,
            asset_type=asset.asset_type,
            quantity=asset.quantity,
            purchase_price=asset.purchase_price,
            current_price=asset.current_price,
            allocation_percentage=allocation
        )
        db.add(db_asset)
    
    db.commit()
    db.refresh(db_portfolio)
    return db_portfolio

@router.get("/{portfolio_id}", response_model=PortfolioResponse)
async def get_portfolio(portfolio_id: int, db: Session = Depends(get_db)):
    """Get portfolio details"""
    portfolio = db.query(Portfolio).filter(Portfolio.id == portfolio_id).first()
    if not portfolio:
        return {"error": "Portfolio not found"}
    return portfolio

@router.get("/user/{user_id}", response_model=List[PortfolioResponse])
async def get_user_portfolios(user_id: int, db: Session = Depends(get_db)):
    """Get all portfolios for a user"""
    portfolios = db.query(Portfolio).filter(Portfolio.user_id == user_id).all()
    return portfolios
