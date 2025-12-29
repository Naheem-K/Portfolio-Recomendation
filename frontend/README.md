# Frontend - Portfolio Recommendation System

React-based frontend for the Portfolio Recommendation System.

## Setup

1. Install dependencies:
```bash
npm install
```

2. Configure API URL:
Create `.env` file:
```
REACT_APP_API_URL=http://localhost:8000/api
```

3. Start development server:
```bash
npm start
```

App will open at: http://localhost:3000

## Project Structure

- `src/pages/` - Page components (Dashboard, Portfolio, Recommendations)
- `src/components/` - Reusable components (Navigation, etc.)
- `src/services/` - API service calls
- `public/` - Static files

## Features

- Dashboard with overview cards
- Portfolio creation and management
- AI-powered recommendation system
- Dark/Light mode toggle
- Responsive design with Chakra UI
