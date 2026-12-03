from django.contrib import admin
from django.utils.html import format_html
from .models import Producto


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = (
        "codigo",
        "nombre",
        "marca",
        "presentacion",
        "mostrar_costo_compra",
        "mostrar_precio_venta",
        "activo",
        "vista_previa_imagen",
    )
    list_filter = ("activo", "marca")
    search_fields = ("codigo", "nombre", "marca", "presentacion")
    list_editable = ("activo",)
    readonly_fields = ("vista_previa_imagen",)
    ordering = ("codigo",)

    @admin.display(description="Costo de compra", ordering="costo_compra")
    def mostrar_costo_compra(self, obj):
        if obj.costo_compra is None:
            return "Q 0.00"
        return f"Q {obj.costo_compra:,.2f}"

    @admin.display(description="Precio de venta", ordering="precio_venta")
    def mostrar_precio_venta(self, obj):
        if obj.precio_venta is None:
            return "Q 0.00"
        return f"Q {obj.precio_venta:,.2f}"

    @admin.display(description="Imagen")
    def vista_previa_imagen(self, obj):
        if obj.imagen:
            return format_html(
                '<img src="{}" style="max-height: 80px; border-radius: 4px;" />',
                obj.imagen.url,
            )
        return "Sin imagen"