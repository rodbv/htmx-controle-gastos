from datetime import datetime
from decimal import Decimal

import pytest
from django.core.exceptions import ValidationError
from model_bakery import baker

from core.models import Ledger


@pytest.fixture
def user():
    return baker.make("auth.User")


@pytest.fixture
def transactions(user):
    baker.make(
        "core.Ledger",
        title="Salary",
        amount=Decimal("1000.00"),
        type="CREDIT",
        timestamp=datetime.now(),
        user=user,
    )
    baker.make(
        "core.Ledger",
        title="Rent",
        amount=Decimal("500.00"),
        type="DEBIT",
        timestamp=datetime.now(),
        user=user,
    )
    return Ledger.objects.all()


@pytest.mark.django_db
def test_create_when_valid_data_should_create_ledger(user):
    transaction = baker.make(
        "core.Ledger",
        title="Test Transaction",
        amount=Decimal("100.00"),
        type="DEBIT",
        timestamp=datetime.now(),
        user=user,
    )
    assert transaction.title == "Test Transaction"
    assert transaction.amount == Decimal("100.00")
    assert transaction.type == "DEBIT"
    assert transaction.user == user


@pytest.mark.django_db
def test_balance_when_has_credit_and_debit_should_return_correct_total(
    transactions, user
):
    balance = Ledger.get_balance(user)
    assert balance == Decimal("500.00")


@pytest.mark.django_db
def test_validate_when_invalid_type_should_raise_error(user):
    invalid_transaction = baker.prepare(
        "core.Ledger",
        title="Invalid Type",
        amount=Decimal("100.00"),
        type="INVALID",
        timestamp=datetime.now(),
        user=user,
    )
    with pytest.raises(ValidationError):
        invalid_transaction.full_clean()


@pytest.mark.django_db
def test_type_badge_when_credit_should_return_credito():
    transaction = baker.make("core.Ledger", type="CREDIT")
    assert transaction.type_badge == "Crédito"


@pytest.mark.django_db
def test_type_badge_when_debit_should_return_debito():
    transaction = baker.make("core.Ledger", type="DEBIT")
    assert transaction.type_badge == "Débito"


@pytest.mark.django_db
def test_amount_display_when_valid_amount_should_format_brazilian_currency():
    transaction = baker.make("core.Ledger", amount=Decimal("1234.56"))
    assert transaction.amount_display == "1.234,56"
