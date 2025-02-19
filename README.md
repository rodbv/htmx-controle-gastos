# HTMX Controle de Gastos

A simple expense tracking application built with Django and HTMX, created as a demonstration for Python Floripa #83 meetup. The project showcases how to build modern web applications with real-time updates using Django + HTMX.

## Stack

- Django 5.1
- HTMX
- PicoCSS
- uv (Python package installer)

## Local Development

1. Create virtual environment and install dependencies:
```bash
uv venv .venv
source .venv/bin/activate
uv pip install .
```

2. Setup database:
```bash
uv python manage.py migrate
uv python manage.py createsuperuser
```

3. Run server:
```bash
uv python manage.py runserver
```

## Testing

```bash
uv python -m pytest
```

## Features

- Credit and debit entries with real-time balance updates
- Clean UI using PicoCSS (no custom CSS)
- HTMX for dynamic updates without page refreshes
- Pytest for testing

## Project Structure

```
├── core/                # Main app
│   ├── models.py       # Ledger model
│   ├── views.py        # View logic
│   ├── admin.py        # Admin interface
│   └── templates/      # HTML templates
├── pyproject.toml      # Project dependencies and settings
└── controle_gastos/    # Project settings
```

---
Created for Python Floripa #83 meetup
