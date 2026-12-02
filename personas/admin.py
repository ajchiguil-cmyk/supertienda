from django.contrib import admin
from .models import Cliente, Vendedor


class BasePersonaAdmin(admin.ModelAdmin):
    list_display = (
        "dpi",
        "nombres",
        "apellidos",
        "telefonos",
        "correo",
        "activo",
    )
    list_filter = ("activo",)
    search_fields = ("dpi", "nombres", "apellidos", "telefonos", "correo")
    list_editable = ("activo",)
    ordering = ("apellidos", "nombres")


@admin.register(Cliente)
class ClienteAdmin(BasePersonaAdmin):
    pass


@admin.register(Vendedor)
class VendedorAdmin(BasePersonaAdmin):
    pass