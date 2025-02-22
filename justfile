# List all available commands
default:
    just --list

install:
    uv sync

# Django management commands
mm:
    uv run python manage.py makemigrations

mi:
    uv run python manage.py migrate

run:
    uv run python manage.py runserver_plus

shell:
    uv run python manage.py shell_plus

# Testing commands
test *args:
    pytest {{args}}

tw:
    ptw

# Collect static files
static:
    uv run python manage.py collectstatic --noinput

# Clean pyc files and cache
clean:
    find . -type f -name "*.pyc" -delete
    find . -type d -name "__pycache__" -delete
    find . -type d -name ".pytest_cache" -delete
