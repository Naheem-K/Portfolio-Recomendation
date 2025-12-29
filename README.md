# Portfolio Recommendation System
## AI-Powered Investment Advisory Platform

A full-stack web application that helps investors optimize their portfolios using machine learning-based recommendations.

### Features

✅ **Portfolio Management**
- Create and manage multiple investment portfolios
- Track individual assets and allocations
- Monitor portfolio performance

✅ **ML-Powered Recommendations**
- Scikit-learn based recommendation engine
- Personalized asset suggestions based on:
  - Risk tolerance (Low, Medium, High)
  - Investment horizon (Short, Medium, Long-term)
  - Current portfolio composition
- Confidence scoring for each recommendation

✅ **Financial Analytics**
- Portfolio allocation visualization
- Asset performance tracking
- Risk assessment and metrics

### Tech Stack

**Backend:**
- Python 3.10+
- FastAPI (async API framework)
- PostgreSQL (database)
- SQLAlchemy (ORM)
- scikit-learn (machine learning)

**Frontend:**
- React 18
- Chakra UI (component library)
- React Router (navigation)
- Axios (HTTP client)
- Recharts (data visualization)

### Project Structure

```
portfolio-recommendation-system/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI entry point
│   │   ├── config.py            # Configuration management
│   │   ├── database/            # Database configuration
│   │   ├── models/              # Database models and schemas
│   │   ├── routes/              # API endpoints
│   │   │   ├── portfolio.py     # Portfolio management endpoints
│   │   │   └── recommendations.py # Recommendation endpoints
│   │   └── ml/
│   │       └── recommender.py   # ML recommendation engine
│   ├── requirements.txt         # Python dependencies
│   └── README.md
│
├── frontend/
│   ├── src/
│   │   ├── pages/               # Page components
│   │   ├── components/          # Reusable UI components
│   │   ├── services/            # API service clients
│   │   └── App.js               # Main app component
│   ├── package.json             # NPM dependencies
│   └── README.md
│
└── README.md (this file)
```

### Getting Started

#### Prerequisites
- Python 3.10+
- Node.js 16+
- PostgreSQL 12+
- npm or yarn

#### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create Python virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Setup PostgreSQL database:
```sql
CREATE DATABASE portfolio_db;
```

5. Configure environment:
```bash
cp .env.example .env
# Edit .env with your database credentials
```

6. Run FastAPI server:
```bash
python -m uvicorn app.main:app --reload
```
- API available at: http://localhost:8000
- Interactive docs: http://localhost:8000/docs

#### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Create `.env` file:
```
REACT_APP_API_URL=http://localhost:8000/api
```

4. Start development server:
```bash
npm start
```
- App available at: http://localhost:3000

### API Endpoints

#### Portfolio Management
- `POST /api/portfolio/create` - Create new portfolio
- `GET /api/portfolio/{id}` - Get portfolio details
- `GET /api/portfolio/user/{user_id}` - Get all user portfolios

#### Recommendations
- `POST /api/recommendations/generate/{portfolio_id}` - Generate ML recommendations
- `GET /api/recommendations/{portfolio_id}` - Get saved recommendations

### ML Recommendation Algorithm

The system uses scikit-learn to provide intelligent portfolio recommendations:

1. **Risk Profile Matching** - Aligns portfolio with user's risk tolerance
2. **Asset Type Optimization** - Suggests optimal allocation across:
   - Stocks (60-80% for growth portfolios)
   - Bonds (25-50% for stability)
   - Real Estate (5-10% for diversification)
   - Crypto (5-10% for growth)
   - Cash (0-15% for liquidity)
3. **Confidence Scoring** - Ranks recommendations by ML model confidence
4. **Reason Generation** - Provides explanations for each recommendation

### Future Enhancements

- Real-time market data integration
- Advanced portfolio optimization algorithms
- Risk metrics and correlation analysis
- Backtesting framework
- Mobile application
- User authentication and authorization
- Email notifications for recommendations
- Historical performance tracking

### License

MIT License - feel free to use this for business and personal projects!

### Contact

For questions or suggestions, please reach out.
