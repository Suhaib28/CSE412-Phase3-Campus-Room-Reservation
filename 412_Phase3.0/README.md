# CSE 412 Phase 3 - Campus Room Reservation

This is a simple starter app for our Phase 3 project.

It uses Flask, PostgreSQL, psycopg2, and a basic HTML page.

## Files

- app.py - Flask app
- schema.sql - database tables
- data_generation.py - sample data
- templates/index.html - web page

## Setup

1. Open pgAdmin and create a database called `cse412_phase3`.
2. Run `schema.sql` in the Query Tool.
3. Open PowerShell in this project folder.
4. Install the libraries:

```powershell
python -m pip install Flask psycopg2-binary
```

5. Enter the PostgreSQL password:

```powershell
$env:PGPASSWORD = Read-Host "Enter PostgreSQL password"
```

6. Add the sample data:

```powershell
python data_generation.py
```

7. Start the app:

```powershell
python app.py
```

8. Open `http://127.0.0.1:5000`.

## What works now

- View available rooms
- Create a reservation
- View reservations
- Cancel a reservation

This is the starter. The team can add the rest of the Phase 3 features from here.

Do not put the PostgreSQL password in the code.
