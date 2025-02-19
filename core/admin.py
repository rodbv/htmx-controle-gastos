from django.contrib import admin
from django.utils.formats import date_format

from .models import Ledger


@admin.register(Ledger)
class LedgerAdmin(admin.ModelAdmin):
    """Admin configuration for Ledger model."""

    list_display = (
        "user",
        "title",
        "amount_display",
        "type_badge",
        "formatted_timestamp",
        "description_short",
    )
    list_filter = ("type", "user", "timestamp")
    search_fields = ("title", "description", "user__username")
    readonly_fields = ("created_at", "updated_at")
    date_hierarchy = "timestamp"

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

    def get_queryset(self, request):
        """Filter queryset to show only user's entries unless superuser."""
        qs = super().get_queryset(request)
        if not request.user.is_superuser:
            return qs.filter(user=request.user)
        return qs

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        """Set and lock user field for non-superusers."""
        if db_field.name == "user" and not request.user.is_superuser:
            kwargs["initial"] = request.user
            kwargs["disabled"] = True
        return super().formfield_for_foreignkey(db_field, request, **kwargs)

    class Media:
        css = {"all": ("admin/css/widgets.css",)}
