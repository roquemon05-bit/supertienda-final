from django.shortcuts import render, redirect
from inventario.models import Producto
from .models import Comentario

def inicio(request):
    return render(request, 'portal_publico/inicio.html')

def catalogo(request):
    productos = Producto.objects.filter(activo=True)
    return render(request, 'portal_publico/catalogo.html', {'productos': productos})

def lista_comentarios(request):
    comentarios = Comentario.objects.all().order_by('-fecha')
    return render(request, 'portal_publico/comentarios.html', {'comentarios': comentarios})

def nuevo_comentario(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre', '').strip() or "Anónimo"
        contenido = request.POST.get('contenido', '').strip()
        if contenido:
            Comentario.objects.create(nombre=nombre, contenido=contenido)
            return redirect('lista_comentarios')
    return render(request, 'portal_publico/form_comentario.html')