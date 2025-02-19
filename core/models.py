from django.db import models
from django.contrib.auth.models import User
from django.db.models import Sum, Case, When, DecimalField


class Ledger(models.Model):
    TRANSACTION_TYPES = [
        ("CREDIT", "Credit"),
        ("DEBIT", "Debit"),
    ]

    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="ledger_entries"
    )
    title = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    type = models.CharField(max_length=6, choices=TRANSACTION_TYPES)
    timestamp = models.DateTimeField()
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} - {self.amount}"

    @property
    def type_badge(self):
        return "Crédito" if self.type == "CREDIT" else "Débito"

    @property
    def amount_display(self):
        return (
            f"{self.amount:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        )

    @classmethod
    def get_balance(cls, user):
        balance = (
            cls.objects.filter(user=user).aggregate(
                balance=Sum(
                    Case(
                        When(type="CREDIT", then="amount"),
                        When(type="DEBIT", then=-1 * models.F("amount")),
                        default=0,
                        output_field=DecimalField(),
                    )
                )
            )["balance"]
            or 0
        )
        return balance

    class Meta:
        ordering = ["-timestamp"]
