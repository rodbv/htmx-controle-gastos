from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils import timezone

from .forms import LedgerForm
from .models import Ledger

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
        form = LedgerForm(initial={"timestamp": timezone.now()})

    ledger_entries = Ledger.objects.filter(user=request.user).order_by("-timestamp")
    balance = Ledger.get_balance(request.user)
    return render(
        request,
        "core/ledger_list.html",
        {"form": form, "ledger_entries": ledger_entries, "balance": balance},
    )
