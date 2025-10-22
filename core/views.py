from http import HTTPStatus

from django.contrib.auth.decorators import login_required
from django.forms.models import model_to_dict
from django.http import HttpRequest, HttpResponse, QueryDict
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views.decorators.http import require_http_methods

from .forms import ContaForm
from .models import Conta

# Create your views here.


@login_required
def conta_list(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        form = ContaForm(request.POST)
        if form.is_valid():
            conta = form.save(commit=False)
            conta.user = request.user
            conta.save()

            if request.htmx:
                response = render(
                    request, "core/conta_list.html#transaction_row", {"transacao": conta}
                )
                response["HX-Trigger"] = "balance-update"
                return response

            return redirect("conta_list")
    else:
        form = ContaForm(initial={"data": timezone.now()})

    transacoes = Conta.objects.filter(user=request.user).order_by("-data")
    balance = Conta.obter_saldo(request.user)
    return render(
        request,
        "core/conta_list.html",
        {"form": form, "transacoes": transacoes, "balance": balance},
    )


@login_required
def get_balance(request: HttpRequest) -> HttpResponse:
    balance = Conta.obter_saldo(request.user)
    return render(
        request, "core/conta_list.html#balance_display", {"balance": balance}
    )


@login_required
@require_http_methods(["DELETE"])
def delete_transaction(request: HttpRequest, pk: int) -> HttpResponse:
    try:
        transacao = Conta.objects.get(pk=pk, user=request.user)
        transacao.delete()

        response = HttpResponse(status=HTTPStatus.OK)
        response["HX-Trigger"] = "balance-update"
        return response

    except Conta.DoesNotExist:
        return HttpResponse(status=HTTPStatus.NOT_FOUND)


@login_required
@require_http_methods(["GET", "PUT"])
def edit_transaction(request: HttpRequest, pk: int) -> HttpResponse:
    try:
        transacao = Conta.objects.get(pk=pk, user=request.user)

        if request.method == "PUT":
            put_data = QueryDict(request.body).dict()
            form = ContaForm(put_data, instance=transacao)
            if form.is_valid():
                transacao = form.save()
                response = render(
                    request,
                    "core/conta_list.html#transaction_row",
                    {"transacao": transacao},
                )
                response["HX-Trigger"] = "balance-update"
                return response

            return HttpResponse(
                form.errors.as_json(),
                status=HTTPStatus.UNPROCESSABLE_ENTITY,
                content_type="application/json",
            )

        # GET request - return the edit form
        form = ContaForm(initial=model_to_dict(transacao))
        return render(
            request,
            "core/conta_list.html#transaction_form",
            {"form": form, "transacao": transacao},
        )

    except Conta.DoesNotExist:
        return HttpResponse(status=HTTPStatus.NOT_FOUND)


@login_required
@require_http_methods(["GET"])
def transaction_details(request: HttpRequest, pk: int) -> HttpResponse:
    try:
        transacao = Conta.objects.get(pk=pk, user=request.user)
        return render(
            request, "core/conta_list.html#transaction_row", {"transacao": transacao}
        )
    except Conta.DoesNotExist:
        return HttpResponse(status=HTTPStatus.NOT_FOUND)