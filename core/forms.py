from django import forms

from .models import Ledger


class LedgerForm(forms.ModelForm):
    class Meta:
        model = Ledger
        fields = ["title", "amount", "type", "timestamp"]
        widgets = {
            "title": forms.TextInput(
                attrs={
                    "placeholder": "Enter title",
                }
            ),
            "amount": forms.NumberInput(
                attrs={
                    "placeholder": "0,00",
                    "step": "0.01",
                }
            ),
            "timestamp": forms.DateTimeInput(
                attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M"
            ),
            "type": forms.Select(
                attrs={
                    "placeholder": "Select type",
                }
            ),
        }
