# Mini Database Management System

A custom-built relational database management system that parses and executes SQL commands, using MongoDB as the underlying storage engine. Built as a university project for the Database Management Systems course.

## Tech Stack

- **Python** (Flask) for the backend server and SQL parser
- **MongoDB** for document-level data storage
- **Vanilla JavaScript / HTML / CSS** for the client-side query interface

## Supported SQL Operations

- `CREATE DATABASE`, `DROP DATABASE`
- `USE <database>`
- `CREATE TABLE` with constraints (primary key, foreign key, unique, not null)
- `DROP TABLE`
- `CREATE INDEX` (single and composite indexes)
- `INSERT INTO` with constraint validation (PK, FK, unique)
- `DELETE FROM` with referential integrity checks
- `SELECT` with:
  - `WHERE` conditions
  - `DISTINCT`
  - `JOIN` (multi-table joins with prefixed columns)
  - `GROUP BY` with aggregation functions
  - `ORDER BY`
  - Index-accelerated lookups

## Architecture

```
BackEnd/
├── Main/               # Flask server and SQL command router
├── Create/             # DDL operations (database, table, index, drop)
├── Insert_Get_From_Mongo/  # DML operations (insert, delete, MongoDB connection)
├── Select/             # Query engine (parser, WHERE evaluator, JOIN executor, aggregations)
│   ├── selectParser.py
│   ├── whereEvaluator.py
│   ├── joinExecutor.py
│   ├── indexReader.py
│   └── aggregationProcessor.py
└── Update/             # Update operations

FrontEnd/
├── html/               # Query interface
├── css/                # Styling
└── scripts/            # API client, DOM manipulation, event handling

MetaData/               # JSON-based database schema definitions
```

## Error Handling

The system validates SQL commands similarly to a real DBMS and returns meaningful error messages:

- **Syntax errors** - invalid SQL statements, malformed queries
- **Type validation** - checks that inserted values match column types (INT, FLOAT, BOOL, DATE, VARCHAR with length limit)
- **Primary key violations** - rejects duplicate primary keys on insert
- **Foreign key enforcement** - validates that referenced rows exist before insert, prevents deletion of rows still referenced by other tables
- **Unique constraint violations** - enforces uniqueness on columns marked as UNIQUE
- **Schema validation** - checks that referenced tables/columns exist when creating foreign keys, validates column count on insert matches table definition
- **Database state checks** - ensures a database is selected (`USE`) before table operations, prevents dropping the currently active database

## How It Works

1. SQL statements are sent to the Flask API via the frontend
2. The command router parses and delegates to the appropriate module
3. Table schemas and constraints are stored as JSON metadata files
4. Actual row data is stored in MongoDB (primary key as `_id`, other values as `#`-separated strings)
5. Indexes are maintained separately and used for accelerated lookups on equality conditions

## Getting Started

```bash
# Start the backend
python -m BackEnd.Main.main

# Open the frontend
# Serve FrontEnd/html/main.html with a live server
```

Requires a running MongoDB instance.
