from django.urls import path

from . import views

urlpatterns = [
    path("", views.ledger_list, name="ledger_list"),
    path("balance/", views.get_balance, name="get_balance"),
    path("transaction/<int:pk>/", views.delete_transaction, name="delete_transaction"),
    path("transaction/<int:pk>/edit/", views.edit_transaction, name="edit_transaction"),
    path(
        "transaction/<int:pk>/details/",
        views.transaction_details,
        name="transaction_details",
    ),
]
