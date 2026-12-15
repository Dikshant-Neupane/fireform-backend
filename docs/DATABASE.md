# Database

FireForm stores templates, submissions, jobs, profiles and LLM settings in a SQL database. Tables are SQLModel models in `app/models/models.py`; the schema is managed with Alembic (`alembic/versions/`).

| Mode | Database | Default location |
|:---|:---|:---|
| Docker (`make fireform`) | PostgreSQL | `postgres` service; set by `DATABASE_URL` in `docker/.env.dev` |
| Desktop app | SQLite | `{userData}/data/fireform.db` (see [DESKTOP](DESKTOP.md)) |

## Setup and migrations

The backend runs `alembic upgrade head` on startup (`app/db/init_db.py`), so a fresh database is created and an existing one is upgraded automatically. With SQLite, a backup is taken before upgrading and restored if the migration fails.

With the Docker stack running:

```bash
make migrate                         # apply pending migrations
make migration msg="describe change" # generate a new migration from model changes
```

## Trying the API

1.  Start the stack (`make fireform`, see the [Setup Guide](1.%20SETUP.md)).
2.  Open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).
3.  Use the Swagger UI to call endpoints, for example `GET /api/v1/templates` or `POST /api/v1/templates/upload`.

## Inspecting the data

- **PostgreSQL:** connect to `127.0.0.1:5432` with any PostgreSQL client, using the credentials in `docker/dev/compose.yml`.
- **SQLite:** open `fireform.db` with any SQLite tool (for example the `sqlite3` CLI or a VS Code SQLite extension).
