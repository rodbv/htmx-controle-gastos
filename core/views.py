from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils import timezone

from .forms import ContaForm
from .models import Conta

# Create your views here.


@login_required
def conta_list(request):
    if request.method == "POST":
        form = ContaForm(request.POST)
        if form.is_valid():
            conta = form.save(commit=False)
            conta.user = request.user
            conta.save()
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
