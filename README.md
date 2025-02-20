# HTMX Controle de Gastos

[English version](README_en.md)

Uma aplicação simples de controle financeiro construída com Django e HTMX, criada como demonstração para o Python Floripa #83. O projeto mostra como construir aplicações web modernas com atualizações em tempo real usando Django + HTMX.

## Stack

- Django 5.1
- HTMX
- Bootstrap 5
- uv (instalador de pacotes Python)

## Funcionalidades

- Lançamentos de crédito e débito com atualização em tempo real do saldo
- Interface moderna usando Bootstrap 5 e CSS customizado
- Design limpo e responsivo com fonte Roboto
- HTMX para atualizações dinâmicas sem recarregar a página
- Testes com Pytest

## Desenvolvimento Local

1. Criar ambiente virtual e instalar dependências:
```bash
uv venv .venv
source .venv/bin/activate
uv pip install .
```

2. Configurar banco de dados:
```bash
uv python manage.py migrate
uv python manage.py createsuperuser
```

3. Configurar pre-commit:
```bash
pre-commit install  # Instala os hooks do git
pre-commit run --all-files  # Executa em todos os arquivos
```

4. Rodar servidor:
```bash
# Servidor normal
uv python manage.py runserver

# Ou com hot reload e debugger
uv python manage.py runserver_plus
```

## Testes

```bash
uv python -m pytest
```

## Estrutura do Projeto

```
├── core/                # Aplicação principal
│   ├── models.py       # Modelo Ledger
│   ├── views.py        # Lógica das views
│   ├── admin.py        # Interface admin
│   └── templates/      # Templates HTML
├── pyproject.toml      # Dependências e configurações
└── controle_gastos/    # Configurações do projeto
```

## Decisões de Design

- Bootstrap 5 para estilização base e sistema de grid
- CSS customizado para estilo específico de app financeiro
- Fonte Roboto para tipografia limpa
- Tema verde claro para contexto financeiro
- Formulário em linha única para entrada rápida de dados
- Tabela responsiva para histórico de transações

## Qualidade de Código

O projeto usa pre-commit para manter a qualidade do código:

- Formatação automática com ruff
- Ordenação de imports com isort
- Atualização de sintaxe Python com pyupgrade
- Remoção de código não utilizado com autoflake
- Verificação de arquivos YAML, JSON e TOML
- Normalização de line endings

---
Criado para o Python Floripa #83
