from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Comentario(models.Model):
    autor = models.CharField(max_length=100, default="Anónimo", verbose_name="Nombre")
    mensaje = models.TextField(verbose_name="Comentario")
    calificacion = models.PositiveSmallIntegerField(
        default=5,
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        verbose_name="Calificación"
    )
    es_positivo = models.BooleanField(default=True, verbose_name="Es positivo")
    creado_en = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")

    class Meta:
        verbose_name = "Comentario"
        verbose_name_plural = "Comentarios"
        ordering = ["-creado_en"]

    def __str__(self):
        return f"{self.autor} ({'Positivo' if self.es_positivo else 'No positivo'})"