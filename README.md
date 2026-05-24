# How to run

The dependencies of the project are listed in `pyproject.toml`.
To install them automatically, one would use dependency management tool, `uv` ([uv](docs.astral.sh/uv))

To create database, one would first fill environment variables.

Here are environment variable names needed to run the app along with example values:

```sh
DJANGO_DBNAME=yet_another_test
DJANGO_DBUSER=yet_another_test
DJANGO_DBPASS=yet_another_test
DJANGO_DBHOST=localhost
DJANGO_DBPORT=5432
DJANGO_SECKEY=""
```

Then the migrations must be done and statics must be collected.
Note that in general static files should be served using different process.
The reason it is done the way it is are the time constraints.

```sh
uv run ./src/manage.py migrate
mkdir ./served/static
uv run ./src/manage.py collectstatic --no-input
uv run uvicorn yet_another_test.asgi:application
```
