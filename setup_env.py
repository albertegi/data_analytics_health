#!/usr/bin/env python3
"""
Environment Setup Script for Database Configuration
"""

import os

def setup_environment():
    """Interactive setup for database environment variables"""
    print("🔧 Database Configuration Setup")
    print("=" * 40)
    
    # Get current values or defaults
    current_host = os.getenv('DB_HOST', 'localhost')
    current_port = os.getenv('DB_PORT', '5432')
    current_db = os.getenv('DB_NAME', 'postgres')
    current_user = os.getenv('DB_USER', 'postgres')
    current_pass = os.getenv('DB_PASSWORD', '')
    
    print(f"Current configuration:")
    print(f"  Host: {current_host}")
    print(f"  Port: {current_port}")
    print(f"  Database: {current_db}")
    print(f"  Username: {current_user}")
    print(f"  Password: {'*' * len(current_pass) if current_pass else '(not set)'}")
    
    print("\nTo set environment variables, run these commands in your terminal:")
    print("export DB_HOST=localhost")
    print("export DB_PORT=5432")
    print("export DB_NAME=your_database_name")
    print("export DB_USER=your_username")
    print("export DB_PASSWORD=your_password")
    
    print("\nOr create a .env file in the project root with:")
    print("DB_HOST=localhost")
    print("DB_PORT=5432")
    print("DB_NAME=your_database_name")
    print("DB_USER=your_username")
    print("DB_PASSWORD=your_password")

if __name__ == "__main__":
    setup_environment()
