# Database Setup Guide

Since you already have your database and tables created in pgAdmin, this guide will help you configure the connection.

## Environment Variables Setup

Create a `.env` file in the project root with your database credentials:

```bash
# PostgreSQL Database Configuration
DB_HOST=localhost
DB_PORT=5432
DB_NAME=your_database_name
DB_USER=your_username
DB_PASSWORD=your_password
```

## Running the Verification Script

The `setup_postgres.py` script has been modified to verify your existing database setup instead of creating new databases and tables.

To run the verification:

```bash
python setup_postgres.py
```

This script will:
1. Test the database connection
2. Verify the database is accessible
3. List all existing tables in your database
4. Provide next steps for your analytics project

## Next Steps

After successful verification:
1. Load your data into the existing tables
2. Run analytics scripts
3. Generate reports
4. Launch the dashboard

## Troubleshooting

If you encounter connection issues:
1. Ensure PostgreSQL service is running
2. Verify your database credentials in the `.env` file
3. Check that your database exists in pgAdmin
4. Confirm the database is accessible from your local machine
