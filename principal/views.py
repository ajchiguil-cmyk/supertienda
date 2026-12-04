from django.shortcuts import redirect, render
from inventario.models import Producto
from .models import Comentario


def inicio_view(request):
    return render(request, "principal/inicio.html")


def comentarios_view(request):
    comentarios_positivos = Comentario.objects.filter(es_positivo=True)
    return render(request, "principal/comentarios.html", {
        "comentarios": comentarios_positivos,
    })


def catalogo_view(request):
    productos = Producto.objects.filter(activo=True).order_by("nombre")
    return render(request, "principal/catalogo.html", {
        "productos": productos,
    })


def enviar_comentario_view(request):
    if request.method == "POST":
        autor = request.POST.get("autor", "").strip() or "Anónimo"
        mensaje = request.POST.get("mensaje", "").strip()

        try:
            calificacion = int(request.POST.get("calificacion", 5))
        except (TypeError, ValueError):
            calificacion = 5
        calificacion = max(1, min(5, calificacion))

        if mensaje:
            Comentario.objects.create(
                autor=autor,
                mensaje=mensaje,
                calificacion=calificacion,
                es_positivo=True,
            )
        return redirect("principal:comentarios")

    return render(request, "principal/enviar_comentario.html")