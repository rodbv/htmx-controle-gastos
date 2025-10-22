from django import forms

from .models import Conta


class ContaForm(forms.ModelForm):
    class Meta:
        model = Conta
        fields = ["titulo", "valor", "tipo", "data"]
        labels = {
            "titulo": "Título",
            "valor": "Valor", 
            "tipo": "Tipo",
            "data": "Data"
        }
        widgets = {
            "titulo": forms.TextInput(
                attrs={
                    "placeholder": "Digite o título",
                }
            ),
            "valor": forms.NumberInput(
                attrs={
                    "placeholder": "0,00",
                    "step": "0.01",
                }
            ),
            "data": forms.DateTimeInput(
                attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M"
            ),
            "tipo": forms.Select(
                attrs={
                    "placeholder": "Selecione o tipo",
                }
            ),
        }
