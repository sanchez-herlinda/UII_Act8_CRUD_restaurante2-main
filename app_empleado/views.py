from django.shortcuts import render, redirect, get_object_or_404
from .models import Empleado

# Create your views here.
def index(request):
    empleados = Empleado.objects.all()
    contexto={'empleadoss': empleados}
    return render(request, 'listar_empleados.html', contexto)

def ver_empleado(request, id):
    empleado = get_object_or_404(Empleado, id=id)
    contexto = {'empleadoss': empleado}
    return render(request, 'ver_empleado.html', contexto) 

def agregar_empleado(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        apellido = request.POST.get('apellido')
        telefono = request.POST.get('telefono')
        email = request.POST.get('email')
        puesto = request.POST.get('puesto')

        Empleado.objects.create(
            nombre=nombre,
            apellido=apellido,
            telefono=telefono,
            email=email,
            puesto=puesto
        )
        return redirect('inicio')
    return render(request, 'agregar_empleado.html')

def editar_empleado(request, id):
    empleado = get_object_or_404(Empleado, id=id) # 1. Recupera el empleado por su ID

    if request.method == 'POST':
        empleado.nombre = request.POST['nombre']
        empleado.apellido = request.POST['apellido']
        empleado.telefono = request.POST['telefono']
        empleado.email = request.POST['email']
        empleado.puesto = request.POST['puesto']
        empleado.save()
        return redirect('inicio') # Redirige a la página principal después de guardar
    # views.py (en editar_empleado)
    else:
        contexto = {'empleado': empleado} # <-- Aquí está el error, deberías usar 'empleado'
        return render(request, 'editar_empleado.html', contexto)
    

def borrar_empleado(request, id):
    empleado = get_object_or_404(Empleado, id=id)
    if request.method == 'POST':
        empleado.delete()
        return redirect('inicio')
    contexto = {'empleado': empleado}
    return render(request, 'borrar_empleado.html', contexto)