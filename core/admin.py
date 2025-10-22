from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from django.forms import ModelForm
from django.utils.formats import date_format
from django.urls import reverse
from django.utils.html import format_html
from django.contrib.admin import AdminSite

from .models import Conta


class CustomAdminSite(AdminSite):
    """Custom admin site with additional home page content."""
    
    def index(self, request, extra_context=None):
        """Override the admin index page to add custom content."""
        extra_context = extra_context or {}
        
        # Add a direct link to Contas admin
        contas_url = reverse('admin:core_conta_changelist')
        extra_context['contas_link'] = {
            'url': contas_url,
            'title': 'Gerenciar Contas',
            'description': 'Visualizar e gerenciar todas as contas financeiras'
        }
        
        return super().index(request, extra_context)
    
    def get_app_list(self, request):
        """Override to ensure Contas appears in the app list."""
        app_list = super().get_app_list(request)
        
        # Find or create the core app
        core_app = None
        for app in app_list:
            if app['app_label'] == 'core':
                core_app = app
                break
        
        if not core_app:
            core_app = {
                'name': 'Core',
                'app_label': 'core',
                'app_url': '/admin/core/',
                'has_module_perms': True,
                'models': []
            }
            app_list.append(core_app)
        
        # Add Contas model to the core app
        contas_model = {
            'name': 'Contas',
            'object_name': 'Conta',
            'admin_url': reverse('admin:core_conta_changelist'),
            'add_url': reverse('admin:core_conta_add'),
            'view_only': False,
        }
        
        # Check if Contas is already in the models list
        contas_exists = any(model['object_name'] == 'Conta' for model in core_app['models'])
        if not contas_exists:
            core_app['models'].append(contas_model)
        
        return app_list


class ContaAdminForm(ModelForm):
    class Meta:
        model = Conta
        fields = ["data", "titulo", "tipo", "valor"]


class ContaAdmin(admin.ModelAdmin):
    """Admin configuration for Conta model."""

    form = ContaAdminForm
    list_display = ("data", "titulo", "tipo", "valor", "user")
    list_filter = ("tipo", "user")
    search_fields = ("titulo",)
    date_hierarchy = "data"
    ordering = ("-data",)
    
    # Portuguese labels for the admin interface
    def get_model_perms(self, request):
        return {
            'add': 'Pode adicionar',
            'change': 'Pode alterar',
            'delete': 'Pode excluir',
            'view': 'Pode visualizar',
        }

    def get_queryset(self, request):
        return super().get_queryset(request).select_related("user")

    def save_model(self, request, obj, form, change):
        if not change:  # Only set user on creation
            obj.user = request.user
        super().save_model(request, obj, form, change)

    def formatted_data(self, obj):
        """Format data in consistent format."""
        return date_format(obj.data, format="Y-m-d H:i")

    formatted_data.short_description = "Data"
    formatted_data.admin_order_field = "data"

    def valor_display(self, obj):
        if obj.tipo == "DEBIT":
            return (
                f"({obj.valor:,.2f})".replace(",", "X")
                .replace(".", ",")
                .replace("X", ".")
            )
        return (
            f"{obj.valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        )

    valor_display.short_description = "Valor"

    def tipo_badge(self, obj):
        return "Crédito" if obj.tipo == "CREDIT" else "Débito"

    tipo_badge.short_description = "Tipo"

    def descricao_short(self, obj):
        """Return truncated description."""
        return (
            obj.descricao[:50] + "..."
            if len(obj.descricao) > 50
            else obj.descricao
        )

    descricao_short.short_description = "Descrição"

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        """Set and lock user field for non-superusers."""
        if db_field.name == "user" and not request.user.is_superuser:
            kwargs["initial"] = request.user
            kwargs["disabled"] = True
        return super().formfield_for_foreignkey(db_field, request, **kwargs)

    class Media:
        css = {"all": ("admin/css/widgets.css",)}


# Register models with custom admin site
admin_site = CustomAdminSite(name='admin')
admin_site.register(Conta, ContaAdmin)
admin_site.register(User, UserAdmin)
