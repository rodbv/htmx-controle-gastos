from decimal import Decimal

import pytest
from django.contrib.auth.models import User
from django.urls import reverse
from model_bakery import baker

from core.models import Ledger


@pytest.fixture
def user():
    return baker.make(User)


@pytest.fixture
def authenticated_client(client, user):
    client.force_login(user)
    return client


@pytest.fixture
def initial_transaction(user):
    return baker.make(
        Ledger,
        user=user,
        title="Test Transaction",
        amount=Decimal("100.00"),
        type="CREDIT",
    )


def test_htmx_add_transaction_returns_partial(authenticated_client, user):
    """Test that HTMX requests return the correct partial."""
    data = {
        "title": "New Transaction",
        "amount": "50.00",
        "type": "CREDIT",
        "timestamp": "2024-03-20 10:00:00",
    }
    response = authenticated_client.post(
        reverse("ledger_list"), data=data, HTTP_HX_REQUEST="true"
    )

    assert response.status_code == 200
    content = response.content.decode()
    assert "New Transaction" in content
    assert "50,00" in content
    assert "Controle Financeiro" not in content
    assert response.headers["HX-Trigger"] == "balance-update"


def test_htmx_get_balance_returns_partial(authenticated_client, initial_transaction):
    """Test that balance endpoint returns the correct partial."""
    response = authenticated_client.get(reverse("get_balance"), HTTP_HX_REQUEST="true")

    assert response.status_code == 200
    content = response.content.decode()
    assert "100,00" in content
    assert "Controle Financeiro" not in content


def test_non_htmx_request_returns_full_page(authenticated_client, user):
    """Test that non-HTMX requests return the full page."""
    data = {
        "title": "New Transaction",
        "amount": "50.00",
        "type": "CREDIT",
        "timestamp": "2024-03-20 10:00:00",
    }
    response = authenticated_client.post(reverse("ledger_list"), data=data)

    assert response.status_code == 302
    assert response.url == reverse("ledger_list")

    # Check the redirected page
    response = authenticated_client.get(response.url)
    assert response.status_code == 200
    assert "Controle Financeiro" in response.content.decode()
