from django.urls import path
from . import views

app_name = "procedimientos"

urlpatterns = [
    path("venta/<int:venta_id>/facturar/", views.facturar_venta, name="facturar_venta"),
]