"""
Database Configuration for PostgreSQL
"""

import os
from sqlalchemy import create_engine
from urllib.parse import quote_plus

# Try to load from .env file if it exists
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    import warnings
    warnings.warn("python-dotenv not installed. Using system environment only.")

DB_CONFIG = {
    'host': os.getenv('DB_HOST'),
    'port': os.getenv('DB_PORT'),
    'database': os.getenv('DB_NAME'),
    'username': os.getenv('DB_USER'),
    'password': os.getenv('DB_PASSWORD'),
}

def get_database_url():
    """Get database URL for SQLAlchemy"""
    password = quote_plus(DB_CONFIG['password'])
    return f"postgresql://{DB_CONFIG['username']}:{password}@{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['database']}"

def get_engine():
    """Get SQLAlchemy engine"""
    return create_engine(get_database_url(), echo=False)

def get_connection_params():
    """Get connection parameters for psycopg2"""
    return {
        'host': DB_CONFIG['host'],
        'port': DB_CONFIG['port'],
        'database': DB_CONFIG['database'], 
        'user': DB_CONFIG['username'],
        'password': DB_CONFIG['password']
    }


