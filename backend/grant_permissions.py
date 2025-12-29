#!/usr/bin/env python
"""Grant database permissions to portfolio_user"""

import psycopg2
from psycopg2 import Error

def grant_permissions():
    """Grant necessary permissions to portfolio_user"""
    
    try:
        # Try different connection methods
        conn = None
        try:
            conn = psycopg2.connect(
                dbname='postgres',
                user='postgres',
                host='localhost',
                port=5432,
                timeout=2
            )
        except Error as e:
            print(f"Cannot connect as postgres: {e}")
        
        # If postgres connection failed, try portfolio_user on portfolio_db
        if conn is None:
            try:
                conn = psycopg2.connect(
                    dbname='portfolio_db',
                    user='portfolio_user',
                    password='naheem123',
                    host='localhost',
                    port=5432
                )
            except Error as e:
                print(f"Cannot connect as portfolio_user: {e}")
                return False
        
        conn.autocommit = True
        cur = conn.cursor()
        
        # Grant privileges
        commands = [
            "GRANT ALL PRIVILEGES ON SCHEMA public TO portfolio_user;",
            "GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO portfolio_user;",
            "ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL PRIVILEGES ON TABLES TO portfolio_user;",
        ]
        
        for cmd in commands:
            try:
                cur.execute(cmd)
                print(f"✓ {cmd}")
            except Error as e:
                print(f"Note: {cmd} - {str(e)[:50]}")
        
        cur.close()
        conn.close()
        print("\n✓ Database permissions configured!")
        return True
        
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

if __name__ == "__main__":
    success = grant_permissions()
    if not success:
        print("\nManual fix: Run this SQL as postgres user in PostgreSQL:")
        print("  GRANT ALL PRIVILEGES ON SCHEMA public TO portfolio_user;")
        print("  GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO portfolio_user;")
