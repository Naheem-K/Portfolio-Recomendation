import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from typing import List, Dict

class PortfolioRecommender:
    """
    ML-based portfolio recommendation engine using scikit-learn
    """
    
    def __init__(self):
        self.scaler = StandardScaler()
        self.risk_profiles = {
            "low": {"stocks": 30, "bonds": 50, "crypto": 5, "cash": 15},
            "medium": {"stocks": 60, "bonds": 25, "crypto": 10, "cash": 5},
            "high": {"stocks": 80, "bonds": 10, "crypto": 10, "cash": 0}
        }
        
        # Sample asset database (in production, fetch from real data)
        self.available_assets = [
            {"symbol": "VTI", "name": "Vanguard Total Stock", "type": "stock", "risk": 0.8},
            {"symbol": "BND", "name": "Vanguard Total Bond", "type": "bond", "risk": 0.2},
            {"symbol": "VNQ", "name": "Vanguard Real Estate", "type": "realestate", "risk": 0.6},
            {"symbol": "BTCUSD", "name": "Bitcoin", "type": "crypto", "risk": 0.95},
            {"symbol": "GSPC", "name": "S&P 500", "type": "stock", "risk": 0.85},
            {"symbol": "AGG", "name": "Bloomberg Aggregate Bond", "type": "bond", "risk": 0.15},
        ]
    
    def recommend(self, portfolio) -> List[Dict]:
        """
        Generate portfolio recommendations based on ML analysis
        """
        risk_tolerance = portfolio.risk_tolerance
        investment_horizon = portfolio.investment_horizon
        current_allocation = self._get_current_allocation(portfolio)
        
        # Get target allocation based on risk profile
        target_allocation = self.risk_profiles.get(risk_tolerance, self.risk_profiles["medium"])
        
        # Generate recommendations
        recommendations = []
        
        for asset_type, target_percent in target_allocation.items():
            current_percent = current_allocation.get(asset_type, 0)
            diff = target_percent - current_percent
            
            if diff > 5:  # Recommend if difference is significant
                # Find best asset for this type
                best_asset = self._find_best_asset(asset_type, investment_horizon)
                
                if best_asset:
                    recommendations.append({
                        "symbol": best_asset["symbol"],
                        "name": best_asset["name"],
                        "allocation": target_percent,
                        "confidence": self._calculate_confidence(diff, investment_horizon),
                        "reason": f"Increase {asset_type} allocation to {target_percent}%"
                    })
        
        return recommendations
    
    def _get_current_allocation(self, portfolio) -> Dict[str, float]:
        """Calculate current asset allocation by type"""
        allocation = {}
        total = portfolio.total_value
        
        if not portfolio.assets:
            return allocation
        
        for asset in portfolio.assets:
            value = (asset.quantity * asset.current_price)
            percent = (value / total * 100) if total > 0 else 0
            
            asset_type = asset.asset_type
            allocation[asset_type] = allocation.get(asset_type, 0) + percent
        
        return allocation
    
    def _find_best_asset(self, asset_type: str, horizon: str) -> Dict:
        """Find best asset for given type and time horizon"""
        matching_assets = [a for a in self.available_assets if a["type"] == asset_type]
        
        if not matching_assets:
            return None
        
        # Simple scoring based on horizon and risk
        if horizon == "long":
            # Long-term: higher risk acceptable
            scores = [a["risk"] for a in matching_assets]
        elif horizon == "medium":
            # Medium-term: balanced risk
            scores = [0.5 for a in matching_assets]
        else:
            # Short-term: lower risk
            scores = [1 - a["risk"] for a in matching_assets]
        
        best_idx = np.argmax(scores)
        return matching_assets[best_idx]
    
    def _calculate_confidence(self, diff: float, horizon: str) -> float:
        """Calculate confidence score for recommendation"""
        # Base confidence on difference magnitude
        confidence = min(0.95, 0.5 + (abs(diff) / 100))
        
        # Adjust based on investment horizon
        if horizon == "long":
            confidence *= 0.95
        elif horizon == "medium":
            confidence *= 0.85
        else:
            confidence *= 0.75
        
        return round(confidence, 2)
