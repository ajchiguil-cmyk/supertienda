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
        "costo_compra",
        "precio_venta",
        "activo",
        "vista_previa_imagen",
    )
    list_filter = ("activo", "marca")
    search_fields = ("codigo", "nombre", "marca", "presentacion")
    list_editable = ("precio_venta", "activo")
    readonly_fields = ("vista_previa_imagen",)
    ordering = ("codigo",)
    
    @admin.display(description="Imagen")
    def vista_previa_imagen(self, obj):
        if obj.imagen:
            return format_html(
                '<img src="{}" style="max-height: 80px; border-radius: 4px;" />',
                obj.imagen.url,
            )
        return "Sin imagen"