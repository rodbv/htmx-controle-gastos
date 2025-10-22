from django.contrib.auth.models import User
from django.db import models
from django.db.models import Case, DecimalField, Sum, When


class Conta(models.Model):
    """Model for financial ledger entries."""

    TRANSACTION_TYPES = [
        ("CREDIT", "Crédito"),
        ("DEBIT", "Débito"),
    ]

    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="transacoes", verbose_name="Usuário"
    )
    titulo = models.CharField(max_length=255, verbose_name="Título")
    valor = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Valor")
    tipo = models.CharField(max_length=6, choices=TRANSACTION_TYPES, verbose_name="Tipo")
    data = models.DateTimeField(verbose_name="Data")
    descricao = models.TextField(blank=True, null=True, verbose_name="Descrição")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Criado em")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Atualizado em")

    def __str__(self):
        return f"{self.titulo} - {self.valor}"

    @property
    def tipo_badge(self):
        """Return the display text for transaction type."""
        return "Crédito" if self.tipo == "CREDIT" else "Débito"

    @property
    def valor_formatado(self):
        """Return formatted amount in Brazilian currency format."""
        return (
            f"{self.valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        )

    @classmethod
    def obter_saldo(cls, user):
        """Calculate total balance for a user."""
        balance = (
            cls.objects.filter(user=user).aggregate(
                balance=Sum(
                    Case(
                        When(tipo="CREDIT", then="valor"),
                        When(tipo="DEBIT", then=-1 * models.F("valor")),
                        default=0,
                        output_field=DecimalField(),
                    )
                )
            )["balance"]
            or 0
        )
        return balance

    class Meta:
        app_label = "core"
        verbose_name = "Conta"
        verbose_name_plural = "Contas"
        ordering = ["-data"]
