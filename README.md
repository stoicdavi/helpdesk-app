# IT Helpdesk Ticketing App

A sample IT helpdesk ticket tracker built with Flask and PostgreSQL.

## Features

- List all tickets with title, description, raiser, and status
- Create tickets assigned to a registered user
- Update a ticket's status (`open`, `in_progress`, `closed`)
- Delete tickets (with a confirmation prompt)
- Health check endpoint that verifies database connectivity

## Tech Stack

- **Backend:** Python 3, Flask
- **Database:** PostgreSQL (via `psycopg2`)
- **Templating:** Jinja2
- **Config:** environment variables loaded from `.env` (`python-dotenv`)

## Project Structure

```
helpdesk-app/
├── app/
│   ├── app.py              # Flask application and routes
│   ├── requirements.txt    # Python dependencies
│   └── templates/
│       └── index.html      # Ticket list and forms
├── db/
│   └── init.sql            # Schema and seed data
└── .env                    # Database credentials (not committed)
```

## Setup

### 1. Install PostgreSQL and create the database

```bash
sudo apt install postgresql
sudo systemctl enable --now postgresql
sudo -u postgres psql
```

In the PostgreSQL prompt:

```sql
CREATE ROLE helpdesk LOGIN;
\password helpdesk
CREATE DATABASE helpdesk OWNER helpdesk;
\q
```

### 2. Configure environment variables

Create a `.env` file in the project root:

```dotenv
DB_HOST=127.0.0.1
DB_PORT=5432
DB_USER=helpdesk
DB_PASSWORD=your-password
DB_NAME=helpdesk
```

### 3. Initialize the schema and seed data

```bash
psql -h 127.0.0.1 -U helpdesk -d helpdesk -W -f db/init.sql
```

### 4. Install dependencies

```bash
python3 -m venv .venv
.venv/bin/pip install -r app/requirements.txt
```

## Running the App

```bash
cd app
../.venv/bin/flask --app app run --debug
```

Then open <http://127.0.0.1:5000>.

For a production-style run:

```bash
cd app
../.venv/bin/gunicorn app:app
```

## Routes

| Method | Path                        | Description                        |
|--------|-----------------------------|------------------------------------|
| GET    | `/`                         | Ticket list and creation form      |
| POST   | `/tickets`                  | Create a ticket                    |
| POST   | `/tickets/<id>/status`      | Update a ticket's status           |
| POST   | `/tickets/<id>/delete`      | Delete a ticket                    |
| GET    | `/health`                   | App + database health check        |

## Health Check

```bash
curl http://127.0.0.1:5000/health
```

Returns `{"status": "OK", "database": "reachable"}` when the database connection works.
