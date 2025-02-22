# HTMX Expense Control

[Versão em Português](README.md)

A simple expense tracking application built with Django and HTMX, created as a demonstration for Python Floripa #83 meetup. The project showcases how to build modern web applications with real-time updates using Django + HTMX.

> Looking for a simpler version? Check out the [v1-pure-html branch](https://github.com/rochacbruno/controle_gastos/tree/v1-pure-html) that uses pure HTML without HTMX.

## Stack

- Django 5.1
- HTMX
- Bootstrap 5
- uv (Python package installer)

## Features

- Credit and debit entries with real-time balance updates
- Modern UI using Bootstrap 5 and custom CSS
- Clean, responsive design with Roboto font
- HTMX for dynamic updates without page refreshes
- Pytest for testing

## Local Development

1. Create virtual environment and install dependencies:
```bash
uv venv .venv
source .venv/bin/activate
just install
```

2. Setup database:
```bash
uv python manage.py migrate
uv python manage.py createsuperuser
```

3. Setup pre-commit:
```bash
pre-commit install  # Install git hooks
pre-commit run --all-files  # Run on all files
```

4. Run server:
```bash
# Normal server
uv python manage.py runserver

# Or with hot reload and debugger
uv python manage.py runserver_plus
```

## Testing

```bash
uv python -m pytest
```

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

## Design Choices

- Bootstrap 5 for base styling and grid system
- Custom CSS for financial app specific styling
- Roboto font for clean typography
- Light green theme for financial context
- Single-line form for quick data entry
- Responsive table for transaction history

## Code Quality

The project uses pre-commit to maintain code quality:

- Automatic formatting with ruff
- Import sorting with isort
- Python syntax updating with pyupgrade
- Unused code removal with autoflake
- YAML, JSON and TOML file checking
- Line ending normalization

---
Created for Python Floripa #83 meetup

## License

This project is licensed under the [MIT License](LICENSE).
