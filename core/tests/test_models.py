from datetime import datetime
from decimal import Decimal

import pytest
from django.core.exceptions import ValidationError
from model_bakery import baker

from core.models import Conta


@pytest.fixture
def user():
    return baker.make("auth.User")


@pytest.fixture
def transactions(user):
    baker.make(
        "core.Conta",
        titulo="Salário",
        valor=Decimal("1000.00"),
        tipo="CREDIT",
        data=datetime.now(),
        user=user,
    )
    baker.make(
        "core.Conta",
        titulo="Aluguel",
        valor=Decimal("500.00"),
        tipo="DEBIT",
        data=datetime.now(),
        user=user,
    )
    return Conta.objects.all()


@pytest.mark.django_db
def test_create_when_valid_data_should_create_ledger(user):
    transaction = baker.make(
        "core.Conta",
        titulo="Transação de Teste",
        valor=Decimal("100.00"),
        tipo="DEBIT",
        data=datetime.now(),
        user=user,
    )
    assert transaction.titulo == "Transação de Teste"
    assert transaction.valor == Decimal("100.00")
    assert transaction.tipo == "DEBIT"
    assert transaction.user == user


@pytest.mark.django_db
def test_balance_when_has_credit_and_debit_should_return_correct_total(
    transactions, user
):
    balance = Conta.obter_saldo(user)
    assert balance == Decimal("500.00")


@pytest.mark.django_db
def test_validate_when_invalid_type_should_raise_error(user):
    invalid_transaction = baker.prepare(
        "core.Conta",
        titulo="Tipo Inválido",
        valor=Decimal("100.00"),
        tipo="INVALID",
        data=datetime.now(),
        user=user,
    )
    with pytest.raises(ValidationError):
        invalid_transaction.full_clean()


@pytest.mark.django_db
def test_type_badge_when_credit_should_return_credito():
    transaction = baker.make("core.Conta", tipo="CREDIT")
    assert transaction.tipo_badge == "Crédito"


@pytest.mark.django_db
def test_type_badge_when_debit_should_return_debito():
    transaction = baker.make("core.Conta", tipo="DEBIT")
    assert transaction.tipo_badge == "Débito"


@pytest.mark.django_db
def test_amount_display_when_valid_amount_should_format_brazilian_currency():
    transaction = baker.make("core.Conta", valor=Decimal("1234.56"))
    assert transaction.valor_formatado == "1.234,56"
