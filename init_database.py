#!/usr/bin/env python
"""
Database initialization script for the Portfolio Recommendation System
This script creates all necessary tables in the PostgreSQL database
"""

import sys
import os

# Add the backend directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

def main():
    try:
        print("Initializing database...")
        from app.database.connection import init_db, engine
        from app.models.portfolio import User, Portfolio, Asset, Recommendation
        
        # Create all tables
        init_db()
        
        print("✓ Database tables created successfully!")
        print("\nCreated tables:")
        print("  - users")
        print("  - portfolios")
        print("  - assets")
        print("  - recommendations")
        
        # Verify connection
        with engine.connect() as connection:
            result = connection.execute("SELECT version()")
            version = result.fetchone()[0]
            print(f"\n✓ Database connection verified!")
            print(f"  PostgreSQL version: {version}")
            
    except Exception as e:
        print(f"✗ Error initializing database: {e}")
        print("\nMake sure:")
        print("  1. PostgreSQL is running")
        print("  2. Database 'portfolio_db' exists")
        print("  3. User 'portfolio_user' exists with correct credentials")
        print("  4. Backend dependencies are installed (pip install -r requirements.txt)")
        sys.exit(1)

if __name__ == "__main__":
    main()
