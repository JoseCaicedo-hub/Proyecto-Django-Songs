from django.shortcuts import render, redirect, get_object_or_404
from .models import Cancion
from .forms import CancionForm
from django.contrib.auth.decorators import login_required


@login_required
def lista_canciones(request):
    canciones = Cancion.objects.all()
    return render(request, 'canciones/lista_canciones.html', {
        'canciones': canciones
    })


@login_required
def crear_cancion(request):
    if request.method == 'POST':
        form = CancionForm(request.POST)
        if form.is_valid():
            cancion = form.save(commit=False)
            cancion.usuario = request.user
            cancion.save()
            return redirect('lista_canciones')
    else:
        form = CancionForm()

    return render(request, 'canciones/crear_cancion.html', {
        'form': form
    })


@login_required
def editar_cancion(request, id):
    cancion = get_object_or_404(Cancion, id=id, usuario=request.user)

    if request.method == 'POST':
        form = CancionForm(request.POST, instance=cancion)
        if form.is_valid():
            form.save()
            return redirect('lista_canciones')
    else:
        form = CancionForm(instance=cancion)

    return render(request, 'canciones/editar_cancion.html', {'form': form})

@login_required
def eliminar_cancion(request, id):
    cancion = get_object_or_404(Cancion, id=id, usuario=request.user)

    if request.method == 'POST':
        cancion.delete()
        return redirect('lista_canciones')

    return render(request, 'canciones/eliminar_cancion.html', {'cancion': cancion})