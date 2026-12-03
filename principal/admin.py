from django.contrib import admin
from .models import Comentario


@admin.register(Comentario)
class ComentarioAdmin(admin.ModelAdmin):
    list_display = ("autor", "es_positivo", "creado_en")
    list_filter = ("es_positivo", "creado_en")
    search_fields = ("autor", "mensaje")
    ordering = ("-creado_en",)