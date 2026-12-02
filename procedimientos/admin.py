from django.contrib import admin
from django.utils.html import format_html
from django.urls import path, reverse
from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from inventario.models import Producto
from .models import Venta, DetalleVenta
from .utils import render_to_pdf

class DetalleVentaInline(admin.TabularInline):
    model = DetalleVenta
    extra = 1
    readonly_fields = ('ver_subtotal',)

    def ver_subtotal(self, obj):
        return f"Q {obj.subtotal:.2f}" if obj.id else "Q 0.00"
    ver_subtotal.short_description = "Subtotal"

@admin.action(description="Generar PDF de ventas seleccionadas")
def exportar_ventas_pdf(modeladmin, request, queryset):
    return render_to_pdf('procedimientos/reporte_multiple.html', {'ventas': queryset})

@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):
    list_display = ('id', 'fecha_hora', 'cliente', 'vendedor', 'mostrar_total', 'boton_factura')
    inlines = [DetalleVentaInline]
    actions = [exportar_ventas_pdf]

    class Media:
        js = ('procedimientos/js/auto_precio.js',)

    def mostrar_total(self, obj):
        return f"Q {obj.total_venta:.2f}"
    mostrar_total.short_description = "Total Venta"

    def boton_factura(self, obj):
        url = reverse('admin:venta-pdf', args=[obj.pk])
        return format_html('<a class="button" href="{}" target="_blank">Imprimir Factura PDF</a>', url)
    boton_factura.short_description = "Factura"

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('<int:venta_id>/pdf/', self.admin_site.admin_view(self.generar_factura_individual), name='venta-pdf'),
            path('api/precio-producto/<int:producto_id>/', self.admin_site.admin_view(self.obtener_precio_producto), name='api-precio-producto'),
        ]
        return custom_urls + urls

    def obtener_precio_producto(self, request, producto_id):
        producto = get_object_or_404(Producto, pk=producto_id)
        return JsonResponse({'precio': str(producto.precio_venta)})

    def generar_factura_individual(self, request, venta_id):
        venta = get_object_or_404(Venta, pk=venta_id)
        return render_to_pdf('procedimientos/factura_individual.html', {'venta': venta})

@admin.register(DetalleVenta)
class DetalleVentaAdmin(admin.ModelAdmin):
    list_display = ('venta', 'producto', 'cantidad', 'precio_actual', 'ver_subtotal')
    readonly_fields = ('precio_actual',)

    def ver_subtotal(self, obj):
        return f"Q {obj.subtotal:.2f}"