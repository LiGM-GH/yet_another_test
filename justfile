set dotenv-load := true

default:
    just --list --list-submodules

run:
    npm run dev
    cd {{ justfile_dir() }}
    rm -r ./served/static/
    mkdir ./served/static/
    uv run ./src/manage.py collectstatic --no-input
    uv run uvicorn yet_another_test.asgi:application

migrate:
    uv run python3 ./src/manage.py migrate

manage +ARGS:
    uv run python3 ./src/manage.py {{ ARGS }}
