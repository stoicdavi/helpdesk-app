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

### Run with Docker (Linux)

From the project root, build the image:

```bash
docker build -t helpdesk-app .
```

PostgreSQL must already be running with a database and credentials configured
as described above. The database must have a `tickets` table with a
`created_by` column. The current `db/init.sql` still references a removed
`users` table and must be corrected before it can initialize a new database.

Run the container using the project's `.env` file:

```bash
docker run -d --name helpdesk-app --network host --env-file .env helpdesk-app
```

Host networking lets the container reach PostgreSQL at `127.0.0.1` on the
Linux host. The app currently uses PostgreSQL's default port (5432); `DB_PORT`
is not read by the application.

Open <http://127.0.0.1:8000> it should be active, you can now add delete or update tickets:
![ App is running successfuly ](image-1.png)

- To check the application health
```bash
curl http://127.0.0.1:8000/health
```
![Healthy application ](image.png)

To view the logs or stop and remove the container:

```bash
docker logs helpdesk-app
docker stop helpdesk-app
docker rm helpdesk-app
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
