set dotenv-load

default:
    just --list --list-submodules

start:
    uv run uvicorn --reload yet_another_test.asgi:application

migrate:
    uv run python3 ./src/manage.py migrate
