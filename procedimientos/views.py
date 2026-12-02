from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import get_object_or_404, render
from .models import Venta


@staff_member_required
def facturar_venta(request, venta_id):
    venta = get_object_or_404(
        Venta.objects.select_related("cliente", "vendedor").prefetch_related("detalles__producto"),
        pk=venta_id,
    )
    return render(request, "procedimientos/factura_venta.html", {"venta": venta})