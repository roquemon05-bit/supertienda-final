from django.contrib import admin
from .models import Comentario

@admin.register(Comentario)
class ComentarioAdmin(admin.ModelAdmin):
    list_display = ('fecha', 'nombre', 'contenido')
    search_fields = ('nombre', 'contenido')
    list_filter = ('fecha',)