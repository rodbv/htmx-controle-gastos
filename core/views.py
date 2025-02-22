from http import HTTPStatus

from django.contrib.auth.decorators import login_required
from django.forms.models import model_to_dict
from django.http import HttpRequest, HttpResponse, QueryDict
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views.decorators.http import require_http_methods

from .forms import LedgerForm
from .models import Ledger

# Create your views here.


@login_required
def ledger_list(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        form = LedgerForm(request.POST)
        if form.is_valid():
            ledger = form.save(commit=False)
            ledger.user = request.user
            ledger.save()

            if request.htmx:
                response = render(
                    request, "core/ledger_list.html#transaction_row", {"entry": ledger}
                )
                response["HX-Trigger"] = "balance-update"
                return response

            return redirect("ledger_list")
    else:
        form = LedgerForm(initial={"timestamp": timezone.now()})

    ledger_entries = Ledger.objects.filter(user=request.user).order_by("-timestamp")
    balance = Ledger.get_balance(request.user)
    return render(
        request,
        "core/ledger_list.html",
        {"form": form, "ledger_entries": ledger_entries, "balance": balance},
    )


@login_required
def get_balance(request: HttpRequest) -> HttpResponse:
    balance = Ledger.get_balance(request.user)
    return render(
        request, "core/ledger_list.html#balance_display", {"balance": balance}
    )


@login_required
@require_http_methods(["DELETE"])
def delete_transaction(request: HttpRequest, pk: int) -> HttpResponse:
    try:
        transaction = Ledger.objects.get(pk=pk, user=request.user)
        transaction.delete()

        response = HttpResponse(status=HTTPStatus.OK)
        response["HX-Trigger"] = "balance-update"
        return response

    except Ledger.DoesNotExist:
        return HttpResponse(status=HTTPStatus.NOT_FOUND)


@login_required
@require_http_methods(["GET", "PUT"])
def edit_transaction(request: HttpRequest, pk: int) -> HttpResponse:
    try:
        transaction = Ledger.objects.get(pk=pk, user=request.user)

        if request.method == "PUT":
            put_data = QueryDict(request.body).dict()
            form = LedgerForm(put_data, instance=transaction)
            if form.is_valid():
                transaction = form.save()
                response = render(
                    request,
                    "core/ledger_list.html#transaction_row",
                    {"entry": transaction},
                )
                response["HX-Trigger"] = "balance-update"
                return response

            return HttpResponse(
                form.errors.as_json(),
                status=HTTPStatus.UNPROCESSABLE_ENTITY,
                content_type="application/json",
            )

        # GET request - return the edit form
        form = LedgerForm(initial=model_to_dict(transaction))
        return render(
            request,
            "core/ledger_list.html#transaction_form",
            {"form": form, "entry": transaction},
        )

    except Ledger.DoesNotExist:
        return HttpResponse(status=HTTPStatus.NOT_FOUND)


@login_required
@require_http_methods(["GET"])
def transaction_details(request: HttpRequest, pk: int) -> HttpResponse:
    try:
        transaction = Ledger.objects.get(pk=pk, user=request.user)
        return render(
            request, "core/ledger_list.html#transaction_row", {"entry": transaction}
        )
    except Ledger.DoesNotExist:
        return HttpResponse(status=HTTPStatus.NOT_FOUND)
