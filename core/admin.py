from django.contrib import admin
from django.forms import ModelForm
from django.utils.formats import date_format

from .models import Ledger


class LedgerAdminForm(ModelForm):
    class Meta:
        model = Ledger
        fields = ["timestamp", "title", "type", "amount"]


@admin.register(Ledger)
class LedgerAdmin(admin.ModelAdmin):
    """Admin configuration for Ledger model."""

    form = LedgerAdminForm
    list_display = ("timestamp", "title", "type", "amount", "user")
    list_filter = ("type", "user")
    search_fields = ("title",)
    date_hierarchy = "timestamp"
    ordering = ("-timestamp",)

    def get_queryset(self, request):
        return super().get_queryset(request).select_related("user")

    def save_model(self, request, obj, form, change):
        if not change:  # Only set user on creation
            obj.user = request.user
        super().save_model(request, obj, form, change)

    def formatted_timestamp(self, obj):
        """Format timestamp in consistent format."""
        return date_format(obj.timestamp, format="Y-m-d H:i")

    formatted_timestamp.short_description = "Date"
    formatted_timestamp.admin_order_field = "timestamp"

    def amount_display(self, obj):
        if obj.type == "DEBIT":
            return (
                f"({obj.amount:,.2f})".replace(",", "X")
                .replace(".", ",")
                .replace("X", ".")
            )
        return (
            f"{obj.amount:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        )

    amount_display.short_description = "Amount"

    def type_badge(self, obj):
        return "Credit" if obj.type == "CREDIT" else "Debit"

    type_badge.short_description = "Type"

    def description_short(self, obj):
        """Return truncated description."""
        return (
            obj.description[:50] + "..."
            if len(obj.description) > 50
            else obj.description
        )

    description_short.short_description = "Description"

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        """Set and lock user field for non-superusers."""
        if db_field.name == "user" and not request.user.is_superuser:
            kwargs["initial"] = request.user
            kwargs["disabled"] = True
        return super().formfield_for_foreignkey(db_field, request, **kwargs)

    class Media:
        css = {"all": ("admin/css/widgets.css",)}
