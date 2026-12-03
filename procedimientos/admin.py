from django.contrib import admin
from django.urls import reverse
from django.utils.html import format_html
from django.utils.timezone import localtime
from .models import DetalleVenta, Venta


class DetalleVentaInline(admin.TabularInline):
    model = DetalleVenta
    extra = 1
    autocomplete_fields = ("producto",)
    readonly_fields = ("mostrar_subtotal",)

    @admin.display(description="Subtotal")
    def mostrar_subtotal(self, obj):
        if not obj or not obj.pk:
            return "Q 0.00"
        return f"Q {obj.subtotal:,.2f}"


@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "fecha_corta",
        "cliente",
        "vendedor",
        "mostrar_total",
        "boton_facturar",
    )
    list_filter = ("fecha_hora", "vendedor")
    search_fields = (
        "id",
        "cliente__dpi",
        "cliente__nombres",
        "cliente__apellidos",
        "vendedor__dpi",
        "vendedor__nombres",
        "vendedor__apellidos",
    )
    autocomplete_fields = ("cliente", "vendedor")
    readonly_fields = ("mostrar_total",)
    inlines = [DetalleVentaInline]
    ordering = ("-fecha_hora",)

    @admin.display(description="Fecha", ordering="fecha_hora")
    def fecha_corta(self, obj):
        if not obj.fecha_hora:
            return ""
        return localtime(obj.fecha_hora).strftime("%d/%m/%y %H:%M")

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.select_related("cliente", "vendedor").prefetch_related("detalles__producto")

    @admin.display(description="Total")
    def mostrar_total(self, obj):
        if not obj or not obj.pk:
            return "Q 0.00"
        return f"Q {obj.total:,.2f}"

    @admin.display(description="Acciones")
    def boton_facturar(self, obj):
        if obj.pk:
            url = reverse("procedimientos:facturar_venta", args=[obj.pk])
            return format_html(
                '<a class="button" href="{}" target="_blank" '
                'style="background:#2b6cb0;color:#fff;padding:4px 10px;'
                'border-radius:4px;text-decoration:none;">Facturar</a>',
                url,
            )
        return "-"


@admin.register(DetalleVenta)
class DetalleVentaAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "venta",
        "producto",
        "cantidad",
        "mostrar_precio_actual",
        "mostrar_subtotal",
    )
    list_filter = ("producto",)
    search_fields = (
        "venta__id",
        "producto__codigo",
        "producto__nombre",
    )
    autocomplete_fields = ("venta", "producto")
    readonly_fields = ("mostrar_subtotal",)
    ordering = ("-id",)

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.select_related("venta", "producto")

    @admin.display(description="Precio actual", ordering="precio_actual")
    def mostrar_precio_actual(self, obj):
        if obj.precio_actual is None:
            return "Q 0.00"
        return f"Q {obj.precio_actual:,.2f}"

    @admin.display(description="Subtotal")
    def mostrar_subtotal(self, obj):
        if not obj or not obj.pk:
            return "Q 0.00"
        return f"Q {obj.subtotal:,.2f}"