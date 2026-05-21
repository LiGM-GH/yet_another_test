set dotenv-load

default:
    just --list --list-submodules

start:
    uv run uvicorn yet_another_test.asgi:application
