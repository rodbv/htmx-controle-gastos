from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Ledger
from .forms import LedgerForm

# Create your views here.


@login_required
def ledger_list(request):
    if request.method == "POST":
        form = LedgerForm(request.POST)
        if form.is_valid():
            ledger = form.save(commit=False)
            ledger.user = request.user
            ledger.save()
            return redirect("ledger_list")
    else:
        form = LedgerForm()

    ledger_entries = Ledger.objects.filter(user=request.user).order_by("-timestamp")
    balance = Ledger.get_balance(request.user)
    return render(
        request,
        "core/ledger_list.html",
        {"form": form, "ledger_entries": ledger_entries, "balance": balance},
    )
