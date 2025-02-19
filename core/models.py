from django.db import models
from django.contrib.auth.models import User


class Ledger(models.Model):
    TRANSACTION_TYPES = [
        ("CREDIT", "Income/Credit"),
        ("DEBIT", "Expense/Debit"),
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

    class Meta:
        ordering = ["-timestamp"]
