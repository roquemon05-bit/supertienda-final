from django.contrib import admin
from .models import Cliente, Vendedor

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('dpi', 'nombres', 'apellidos', 'telefonos', 'email', 'activo')
    search_fields = ('dpi', 'nombres', 'apellidos')
    list_filter = ('activo',)

@admin.register(Vendedor)
class VendedorAdmin(admin.ModelAdmin):
    list_display = ('dpi', 'nombres', 'apellidos', 'telefonos', 'email', 'activo')
    search_fields = ('dpi', 'nombres', 'apellidos')
    list_filter = ('activo',)