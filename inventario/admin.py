from django.contrib import admin
from .models import Producto

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nombre', 'marca', 'presentacion', 'costo_compra', 'precio_venta', 'activo')
    search_fields = ('codigo', 'nombre', 'marca')
    list_filter = ('activo', 'marca')