-- setup_postgres.sql
-- Run this file as a Postgres superuser (e.g. `psql -U postgres -f setup_postgres.sql`).
-- It will create a role, database, and grant privileges required by the application.

-- 1) Create role (user) for the application
CREATE ROLE portfolio_user WITH LOGIN PASSWORD 'naheem123';

-- 2) Create database owned by the application user
CREATE DATABASE portfolio_db OWNER portfolio_user;

-- 3) Connect to the new database and grant schema/table privileges
\connect portfolio_db

-- Give usage and create privileges on public schema
GRANT USAGE ON SCHEMA public TO portfolio_user;
GRANT CREATE ON SCHEMA public TO portfolio_user;

-- Ensure privileges on sequences (for SERIAL columns)
GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA public TO portfolio_user;

-- Grant default privileges for future tables created in schema public
ALTER DEFAULT PRIVILEGES IN SCHEMA public
  GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO portfolio_user;

-- (Optional) Grant all on database itself
GRANT ALL PRIVILEGES ON DATABASE portfolio_db TO portfolio_user;

-- End of script
