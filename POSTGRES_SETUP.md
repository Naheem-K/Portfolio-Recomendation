# PostgreSQL Setup Instructions for Windows

## Prerequisites
- PostgreSQL installed and running on your machine
- If not installed, download from: https://www.postgresql.org/download/windows/

## Step 1: Create Database and User

Run the PowerShell setup script:

```powershell
# Open PowerShell as Administrator, then run:
.\setup_postgres.ps1
```

This will create:
- **Database**: `portfolio_db`
- **User**: `portfolio_user`
- **Password**: `naheem123`

If PostgreSQL is not found, add it to your PATH or install it.

## Step 2: Install Backend Dependencies

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Step 3: Initialize Database Tables

```bash
# From the project root directory
python init_database.py
```

Or manually:
```bash
# From the backend directory
python -c "from app.database.connection import init_db; init_db()"
```

## Step 4: Verify Setup

You can verify your PostgreSQL setup by connecting directly:

```bash
psql -U portfolio_user -h localhost -d portfolio_db
```

Then run a query:
```sql
SELECT * FROM users;
```

## Step 5: Start the Backend Server

```bash
cd backend
venv\Scripts\activate
python -m uvicorn app.main:app --reload
```

API will be available at: http://localhost:8000

## Troubleshooting

### "psql is not recognized"
- Add PostgreSQL bin folder to your PATH
- Default location: `C:\Program Files\PostgreSQL\15\bin`

### "Role 'portfolio_user' already exists"
- This is okay, the user was created in a previous setup
- The script will skip creation

### "Database 'portfolio_db' already exists"
- This is okay, drop it if you need a fresh start:
  ```sql
  DROP DATABASE IF EXISTS portfolio_db;
  ```

### "Connection refused"
- Make sure PostgreSQL service is running
- Check Services panel or restart PostgreSQL

## Database Schema

Your system includes the following tables:

**users** - Application users
- id (Primary Key)
- username, email, password_hash
- created_at

**portfolios** - User investment portfolios
- id (Primary Key)
- user_id (Foreign Key)
- name, description, total_value
- risk_tolerance (low/medium/high)
- investment_horizon (short/medium/long)
- created_at, updated_at

**assets** - Individual investments in a portfolio
- id (Primary Key)
- portfolio_id (Foreign Key)
- symbol, name, asset_type (stock/bond/crypto/etc)
- quantity, purchase_price, current_price
- allocation_percentage
- created_at

**recommendations** - AI recommendations for portfolios
- id (Primary Key)
- portfolio_id (Foreign Key)
- asset_symbol, asset_name
- recommended_allocation, confidence_score
- reason (recommendation explanation)
- created_at
