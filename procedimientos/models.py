from decimal import Decimal
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from inventario.models import Producto
from personas.models import Cliente, Vendedor


class Venta(models.Model):
    fecha_hora = models.DateTimeField(auto_now_add=True, verbose_name="Fecha y hora")
    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.PROTECT,
        related_name="ventas",
        verbose_name="Cliente",
    )
    vendedor = models.ForeignKey(
        Vendedor,
        on_delete=models.PROTECT,
        related_name="ventas_atendidas",
        verbose_name="Vendedor",
    )

    class Meta:
        verbose_name = "Venta"
        verbose_name_plural = "Ventas"

    @property
    def total(self):
        return sum((detalle.subtotal for detalle in self.detalles.all()), Decimal("0.00"))

    def __str__(self):
        fecha = self.fecha_hora.strftime("%Y-%m-%d %H:%M") if self.fecha_hora else "Borrador"
        return f"Venta #{self.id or 'Nuevo'} - {fecha}"


class DetalleVenta(models.Model):
    venta = models.ForeignKey(
        Venta,
        on_delete=models.PROTECT,
        related_name="detalles",
        verbose_name="Venta",
    )
    producto = models.ForeignKey(
        Producto,
        on_delete=models.PROTECT,
        related_name="detalles_venta",
        verbose_name="Producto",
    )
    cantidad = models.PositiveIntegerField(
        default=1,
        validators=[MinValueValidator(1)],
        verbose_name="Cantidad",
    )
    precio_actual = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True,
        validators=[MinValueValidator(0)],
        verbose_name="Precio actual",
    )

    class Meta:
        verbose_name = "Detalle de venta"
        verbose_name_plural = "Detalles de venta"

    def clean(self):
        super().clean()
        if self.producto_id:
            precio_a_validar = (
                self.precio_actual
                if self.precio_actual is not None
                else self.producto.precio_venta
            )
            if precio_a_validar < self.producto.costo_compra:
                raise ValidationError({
                    "precio_actual": (
                        f"El precio ({precio_a_validar}) no puede ser menor "
                        f"al costo de compra del producto ({self.producto.costo_compra})."
                    )
                })

    def save(self, *args, **kwargs):
        if self.producto_id and self.precio_actual is None:
            self.precio_actual = self.producto.precio_venta
        super().save(*args, **kwargs)

    @property
    def subtotal(self):
        if self.cantidad is not None and self.precio_actual is not None:
            return self.cantidad * self.precio_actual
        return Decimal("0.00")

    def __str__(self):
        prod = self.producto.nombre if self.producto_id else "Sin producto"
        return f"{prod} x{self.cantidad} (Venta #{self.venta_id or 'Nueva'})"