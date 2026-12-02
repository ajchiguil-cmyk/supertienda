from django.urls import path
from . import views

app_name = "principal"

urlpatterns = [
    path("", views.comentarios_view, name="comentarios"),
]