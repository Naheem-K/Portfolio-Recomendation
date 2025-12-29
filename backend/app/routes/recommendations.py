from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.models.schemas import RecommendationResponse
from app.models.portfolio import Recommendation, Portfolio
from app.database.connection import get_db
from app.ml.recommender import PortfolioRecommender

router = APIRouter()
recommender = PortfolioRecommender()

@router.post("/generate/{portfolio_id}")
async def generate_recommendations(
    portfolio_id: int,
    db: Session = Depends(get_db)
):
    """Generate ML-based portfolio recommendations"""
    portfolio = db.query(Portfolio).filter(Portfolio.id == portfolio_id).first()
    
    if not portfolio:
        return {"error": "Portfolio not found"}
    
    # Get recommendations from ML model
    recommendations = recommender.recommend(portfolio)
    
    # Save recommendations to database
    for rec in recommendations:
        db_recommendation = Recommendation(
            portfolio_id=portfolio_id,
            asset_symbol=rec["symbol"],
            asset_name=rec["name"],
            recommended_allocation=rec["allocation"],
            confidence_score=rec["confidence"],
            reason=rec["reason"]
        )
        db.add(db_recommendation)
    
    db.commit()
    
    return {
        "portfolio_id": portfolio_id,
        "recommendations": recommendations,
        "message": "Recommendations generated successfully"
    }

@router.get("/{portfolio_id}", response_model=List[RecommendationResponse])
async def get_recommendations(
    portfolio_id: int,
    db: Session = Depends(get_db)
):
    """Get saved recommendations for a portfolio"""
    recommendations = db.query(Recommendation).filter(
        Recommendation.portfolio_id == portfolio_id
    ).all()
    return recommendations
