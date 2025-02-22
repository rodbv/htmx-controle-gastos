from decimal import Decimal
from http import HTTPStatus
from urllib.parse import urlencode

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

    assert response.status_code == HTTPStatus.OK
    content = response.content.decode()
    assert "New Transaction" in content
    assert "50,00" in content
    assert "Controle Financeiro" not in content
    assert response.headers["HX-Trigger"] == "balance-update"


def test_htmx_get_balance_returns_partial(authenticated_client, initial_transaction):
    """Test that balance endpoint returns the correct partial."""
    response = authenticated_client.get(reverse("get_balance"), HTTP_HX_REQUEST="true")

    assert response.status_code == HTTPStatus.OK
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

    assert response.status_code == HTTPStatus.FOUND
    assert response.url == reverse("ledger_list")

    # Check the redirected page
    response = authenticated_client.get(response.url)
    assert response.status_code == HTTPStatus.OK
    assert "Controle Financeiro" in response.content.decode()


def test_edit_transaction_get_returns_form(authenticated_client, initial_transaction):
    """Test that GET request to edit returns the form partial."""
    response = authenticated_client.get(
        reverse("edit_transaction", args=[initial_transaction.pk]),
        HTTP_HX_REQUEST="true",
    )

    assert response.status_code == HTTPStatus.OK
    content = response.content.decode()
    assert "form" in content
    assert "Test Transaction" in content
    assert "100.00" in content


def test_edit_transaction_put_updates_transaction(
    authenticated_client, initial_transaction
):
    """Test that PUT request updates the transaction."""
    data = {
        "title": "Updated Transaction",
        "amount": "150.00",
        "type": "CREDIT",
        "timestamp": "2024-03-20 10:00:00",
    }
    response = authenticated_client.put(
        reverse("edit_transaction", args=[initial_transaction.pk]),
        data=urlencode(data),  # Encode data as form data
        content_type="application/x-www-form-urlencoded",
        HTTP_HX_REQUEST="true",
        HTTP_X_CSRFTOKEN="dummy",
    )

    assert response.status_code == HTTPStatus.OK
    content = response.content.decode()
    assert "Updated Transaction" in content
    assert "150,00" in content
    assert response.headers["HX-Trigger"] == "balance-update"

    # Verify database update
    updated = Ledger.objects.get(pk=initial_transaction.pk)
    assert updated.title == "Updated Transaction"
    assert updated.amount == Decimal("150.00")


def test_transaction_details_returns_row(authenticated_client, initial_transaction):
    """Test that details endpoint returns the row partial."""
    response = authenticated_client.get(
        reverse("transaction_details", args=[initial_transaction.pk]),
        HTTP_HX_REQUEST="true",
    )

    assert response.status_code == HTTPStatus.OK
    content = response.content.decode()
    assert "Test Transaction" in content
    assert "100,00" in content
    assert "Controle Financeiro" not in content


def test_delete_transaction_removes_row(authenticated_client, initial_transaction):
    """Test that DELETE request removes the transaction."""
    response = authenticated_client.delete(
        reverse("delete_transaction", args=[initial_transaction.pk]),
        HTTP_HX_REQUEST="true",
    )

    assert response.status_code == HTTPStatus.OK
    assert response.headers["HX-Trigger"] == "balance-update"
    assert not Ledger.objects.filter(pk=initial_transaction.pk).exists()
