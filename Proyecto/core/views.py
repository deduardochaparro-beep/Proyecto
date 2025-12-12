from django.shortcuts import render, get_object_or_404, redirect
from .models import Libro, Reserva, Perfil
from .forms import PerfilForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required


def catalogo(request):
    libros = Libro.objects.all()
    return render(request, 'core/catalogo.html', {'libros': libros})


def detalle_libro(request, libro_id):
    libro = get_object_or_404(Libro, id=libro_id)
    return render(request, 'core/detalle_libro.html', {'libro': libro})


@login_required
def reserva_libro(request, libro_id):
    libro = get_object_or_404(Libro, id=libro_id)
    
    if request.method == 'POST':
        nombre = request.user.username
        email = request.user.email
        
        cantidad = request.POST.get('cantidad')
        cantidad_num = int(cantidad)

        if libro.stock >= cantidad_num:
            libro.stock = libro.stock - cantidad_num
            libro.save()

            
            Reserva.objects.create(
                libro=libro,
                usuario=request.user,  
                nombre=nombre,
                email=email,
                cantidad=cantidad_num
            )
            
            return render(request, 'core/reserva_exitosa.html', {
                'libro': libro, 
                'nombre': nombre,
                'cantidad': cantidad
            })
            
    return render(request, 'core/formulario_reserva.html', {'libro': libro})


def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('catalogo')
    else:
        form = UserCreationForm()
    return render(request, 'registration/registro.html', {'form': form})


@login_required
def mis_reservas(request):
   
    reservas = Reserva.objects.filter(usuario=request.user).order_by('-fecha_creacion')
    
    return render(request, 'core/mis_reservas.html', {'reservas': reservas})


@login_required
def mi_perfil(request):
    perfil, created = Perfil.objects.get_or_create(usuario=request.user)

    if request.method == 'POST':
        form = PerfilForm(request.POST, instance=perfil)
        if form.is_valid():
            form.save()
            return redirect('catalogo') 
    else:
        form = PerfilForm(instance=perfil)

    return render(request, 'core/mi_perfil.html', {'form': form})