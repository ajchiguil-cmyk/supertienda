from django.core.validators import RegexValidator
from django.db import models

validador_dpi = RegexValidator(
    regex=r'^\d{13}$',
    message='El DPI debe contener exactamente 13 dígitos numéricos.'
)


class BasePersona(models.Model):
    dpi = models.CharField(
        max_length=13,
        primary_key=True,
        unique=True,
        validators=[validador_dpi],
        verbose_name='DPI (13 dígitos)'
    )
    nombres = models.CharField(max_length=120, verbose_name='Nombres')
    apellidos = models.CharField(max_length=120, verbose_name='Apellidos')
    telefonos = models.CharField(max_length=100, verbose_name='Teléfonos')
    correo = models.EmailField(max_length=150, blank=True, null=True, verbose_name='Correo electrónico')
    direccion = models.TextField(verbose_name='Dirección')
    activo = models.BooleanField(default=True, verbose_name='Activo')

    def nombre_completo(self):
        return f'{self.nombres} {self.apellidos}'


class Cliente(BasePersona):
    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"
        
    def __str__(self):
        return f'{self.nombre_completo()} ({self.dpi})'


class Vendedor(BasePersona):
    class Meta:
        verbose_name = "Vendedor"
        verbose_name_plural = "Vendedores"
    def __str__(self):
        return f'{self.nombre_completo()} ({self.dpi})'