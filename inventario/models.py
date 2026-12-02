from django.db import models

class Producto(models.Model):
    codigo = models.CharField(max_length=30, unique=True, verbose_name="Codigo")
    nombre = models.CharField(max_length=150)
    marca = models.CharField(max_length=100)
    presentacion = models.CharField(max_length=100, verbose_name="Presentacion")
    costo_compra = models.DecimalField(max_digits=10, decimal_places=2)
    precio_venta = models.DecimalField(max_digits=10, decimal_places=2)
    activo = models.BooleanField(default=True)
    imagen = models.ImageField(upload_to='productos/', null=True, blank=True)

    def __str__(self):
        return f"[{self.codigo}] {self.nombre} - {self.presentacion}"