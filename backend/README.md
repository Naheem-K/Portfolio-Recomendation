# Backend - Portfolio Recommendation System

Python FastAPI backend with PostgreSQL and scikit-learn ML models.

## Setup

1. Create virtual environment:
```bash
python -m venv venv
venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure database:
- Create PostgreSQL database named `portfolio_db`
- Copy `.env.example` to `.env` and update DATABASE_URL

4. Run the server:
```bash
python -m uvicorn app.main:app --reload
```

Server will be at: http://localhost:8000
API Docs: http://localhost:8000/docs

## Project Structure

- `app/main.py` - FastAPI application entry point
- `app/routes/` - API endpoints
- `app/models/` - Database models and schemas
- `app/database/` - Database connection and initialization
- `app/ml/recommender.py` - ML recommendation engine using scikit-learn

## API Endpoints

- POST `/api/portfolio/create` - Create new portfolio
- GET `/api/portfolio/{id}` - Get portfolio details
- POST `/api/recommendations/generate/{id}` - Generate recommendations
- GET `/api/recommendations/{id}` - Get saved recommendations
