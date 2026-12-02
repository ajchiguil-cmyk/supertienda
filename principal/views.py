from django.shortcuts import render

from django.shortcuts import redirect, render
from .models import Comentario


def comentarios_view(request):
    if request.method == "POST":
        autor = request.POST.get("autor", "").strip() or "Anónimo"
        mensaje = request.POST.get("mensaje", "").strip()
        if mensaje:
            Comentario.objects.create(
                autor=autor,
                mensaje=mensaje,
                es_positivo=True,
            )
        return redirect("principal:comentarios")

    comentarios_positivos = Comentario.objects.filter(es_positivo=True)
    return render(request, "principal/comentarios.html", {
        "comentarios": comentarios_positivos,
    })
