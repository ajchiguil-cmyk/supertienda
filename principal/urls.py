from django.urls import path
from . import views

app_name = "principal"

urlpatterns = [
    path("", views.inicio_view, name="inicio"),
    path("catalogo/", views.catalogo_view, name="catalogo"),
    path("comentarios/", views.comentarios_view, name="comentarios"),
    path("comentarios/nuevo/", views.enviar_comentario_view, name="enviar_comentario"),
]