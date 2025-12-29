# Portfolio Recommendation System - Setup Guide

## Quick Start

### 1. Backend Setup

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Setup PostgreSQL database
psql -U postgres
CREATE DATABASE portfolio_db;

# Configure environment
cp .env.example .env
# Edit .env with your database URL

# Run migrations/create tables
python -c "from app.database.connection import init_db; init_db()"

# Start server
python -m uvicorn app.main:app --reload
```

API will be available at: **http://localhost:8000**

### 2. Frontend Setup

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Create environment file
echo "REACT_APP_API_URL=http://localhost:8000/api" > .env

# Start development server
npm start
```

App will open at: **http://localhost:3000**

## Key Features

- ✅ Full-stack web application
- ✅ ML-powered portfolio recommendations using scikit-learn
- ✅ PostgreSQL database integration
- ✅ RESTful API with FastAPI
- ✅ Modern React UI with Chakra UI
- ✅ Risk-based portfolio optimization
- ✅ Real-time recommendations

## Database Schema

Run this SQL to initialize your PostgreSQL database:

```sql
CREATE DATABASE portfolio_db;
```

Then run the schema from `database_schema.sql` in the root directory.

## Project Features

### Portfolio Management
- Create and manage investment portfolios
- Track assets and allocations
- Monitor portfolio composition

### ML Recommendations
- Risk-based asset allocation suggestions
- Confidence scoring for recommendations
- Personalized to investment horizon
- Reasons for each recommendation

### User Interface
- Dashboard overview
- Portfolio creation form
- Recommendation display
- Dark/light mode support
- Responsive design

## API Documentation

Once backend is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Technology Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React 18, Chakra UI, React Router |
| Backend | Python 3.10+, FastAPI, SQLAlchemy |
| Database | PostgreSQL 12+ |
| ML | scikit-learn, pandas, numpy |

## Troubleshooting

### Database connection error
- Ensure PostgreSQL is running
- Check DATABASE_URL in .env file
- Verify database exists: `psql -U postgres -l`

### Port already in use
- Backend: Change port in `app.main.py` (default 8000)
- Frontend: Add `PORT=3001 npm start` (default 3000)

### Module not found errors
- Backend: Ensure virtual environment is activated
- Frontend: Run `npm install` to install dependencies

## Next Steps

1. Implement user authentication
2. Add real-time market data integration
3. Create advanced portfolio analytics
4. Build mobile app version
5. Deploy to cloud (AWS, Heroku, etc.)

Happy coding! 🚀
