from django.db import models
from personas.models import Cliente, Vendedor
from inventario.models import Producto

class Venta(models.Model):
    fecha_hora = models.DateTimeField(auto_now_add=True, verbose_name="Fecha y Hora")
    vendedor = models.ForeignKey(Vendedor, on_delete=models.PROTECT)
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT)

    @property
    def total_venta(self):
        return sum(detalle.subtotal for detalle in self.detalles.all())

    def __str__(self):
        return f"Venta #{self.id} - {self.cliente.nombres} ({self.fecha_hora.strftime('%d/%m/%Y')})"

class DetalleVenta(models.Model):
    venta = models.ForeignKey(Venta, related_name='detalles', on_delete=models.PROTECT)
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    cantidad = models.PositiveIntegerField(default=1)
    precio_actual = models.DecimalField(
        max_digits=10, decimal_places=2, verbose_name="Precio Unitario", blank=True, null=True
    )

    @property
    def subtotal(self):
        if self.cantidad and self.precio_actual:
            return self.cantidad * self.precio_actual
        return 0

    def save(self, *args, **kwargs):
        if not self.precio_actual and self.producto:
            self.precio_actual = self.producto.precio_venta
        super().save(*args, **kwargs)