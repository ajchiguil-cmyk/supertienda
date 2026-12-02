from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models


class Producto(models.Model):
    codigo = models.CharField(
        max_length=40,
        primary_key=True,
        unique=True,
        verbose_name='Código'
    )
    nombre = models.CharField(max_length=150, verbose_name='Nombre')
    marca = models.CharField(max_length=100, blank=True, verbose_name='Marca')
    presentacion = models.CharField(max_length=100, blank=True, verbose_name='Presentación')
    costo_compra = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name='Costo de compra'
    )
    precio_venta = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name='Precio de venta'
    )
    activo = models.BooleanField(default=True, verbose_name='Activo')
    imagen = models.ImageField(
        upload_to='productos/',
        blank=True,
        null=True,
        verbose_name='Imagen'
    )
    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
    
    def clean(self):
        super().clean()
        if self.precio_venta is not None and self.costo_compra is not None:
            if self.precio_venta < self.costo_compra:
                raise ValidationError({
                    "precio_venta": (
                        f"El precio de venta ({self.precio_venta}) no puede ser menor "
                        f"que el costo de compra ({self.costo_compra})."
                    )
                })

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.codigo} - {self.nombre}'