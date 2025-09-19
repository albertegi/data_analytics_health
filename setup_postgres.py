#!/usr/bin/env python3
"""
PostgreSQL Connection Script for NHS Data Analytics Project
Connects to existing database created in pgAdmin
"""

import os
import sys
from sqlalchemy import create_engine, text

# Add config directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'config'))
from database_config import get_database_url

def connect_to_database():
    """Connect to the PostgreSQL database using SQLAlchemy with connection pooling"""
    try:
        engine = create_engine(get_database_url(), echo=False, future=True)
        with engine.connect() as conn:
            result = conn.execute(text("SELECT current_database();"))
            print(f"✅ Connected to database: {result.scalar()}")
        return True
    except Exception as e:
        print(f"❌ Error connecting to database: {e}")
        print("\nTroubleshooting:")
        print("1. Make sure PostgreSQL is running: brew services start postgresql")
        print("2. Check if the database exists in pgAdmin")
        print("3. Verify your credentials in environment variables")
        return False



def main():
    """Main function to connect to PostgreSQL database"""
    print("🔗 Connecting to PostgreSQL Database")
    print("=" * 40)
    
    # Connect to the database
    if connect_to_database():
        print("\n🎉 Database connection successful!")
    else:
        print("\n❌ Failed to connect to database")
        print("Please check your database credentials in config/database_config.py")

if __name__ == "__main__":
    main()
