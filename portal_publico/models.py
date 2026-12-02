from django.db import models

class Comentario(models.Model):
    fecha = models.DateTimeField(auto_now_add=True)
    nombre = models.CharField(max_length=100, blank=True, null=True, default="Anonimo")
    contenido = models.TextField()

    def __str__(self):
        return f"{self.nombre or 'Anonimo'} - {self.fecha.strftime('%d/%m/%Y')}"