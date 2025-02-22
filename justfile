# List all available commands
default:
    @just --list

install:
    uv sync

# Django management commands
mm:
    python manage.py makemigrations

mi:
    python manage.py migrate

run:
    python manage.py runserver_plus

shell:
    python manage.py shell_plus

# Testing commands
test *args:
    pytest {{args}}

tw:
    ptw

# Collect static files
static:
    python manage.py collectstatic --noinput

# Clean pyc files and cache
clean:
    find . -type f -name "*.pyc" -delete
    find . -type d -name "__pycache__" -delete
    find . -type d -name ".pytest_cache" -delete
