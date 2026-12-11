from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .forms import TareaForm
from .models import Tarea


def inicio(request):
    return render(request, 'web/index.html')


def login(request):
    if request.user.is_authenticated:
        return redirect('panel')

    error = None
    siguiente = request.POST.get('next') or request.GET.get('next', '')
    if request.method == 'POST':
        usuario = request.POST.get('usuario', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=usuario, password=password)
        if user is not None:
            auth_login(request, user)
            if siguiente and url_has_allowed_host_and_scheme(
                siguiente, allowed_hosts={request.get_host()}, require_https=request.is_secure()
            ):
                return redirect(siguiente)
            return redirect('panel')
        error = 'Usuario o contraseña incorrectos.'

    return render(request, 'web/login.html', {'error': error, 'siguiente': siguiente})


@require_POST
def salir(request):
    auth_logout(request)
    return redirect('login')


@login_required
def panel(request):
    tareas_usuario = Tarea.objects.filter(usuario=request.user)
    pendientes = tareas_usuario.filter(completada=False)
    terminadas = tareas_usuario.filter(completada=True)
    contexto = {
        'tareas_pendientes': pendientes.count(),
        'tareas_urgentes': pendientes.filter(prioridad__gte=70).count(),
        'tareas_terminadas': terminadas.count(),
        'tareas': pendientes,
        'tareas_completadas': terminadas,
        'formulario': TareaForm(),
    }
    return render(request, 'web/panel.html', contexto)


@login_required
@require_POST
def agregar_tarea(request):
    formulario = TareaForm(request.POST)
    if formulario.is_valid():
        tarea = formulario.save(commit=False)
        tarea.usuario = request.user
        tarea.save()
        messages.success(request, 'Tarea agregada correctamente.')
        return redirect('panel')

    # Muestra los errores de campos en el mismo formulario del panel.
    tareas_usuario = Tarea.objects.filter(usuario=request.user)
    pendientes = tareas_usuario.filter(completada=False)
    terminadas = tareas_usuario.filter(completada=True)
    return render(request, 'web/panel.html', {
        'tareas_pendientes': pendientes.count(),
        'tareas_urgentes': pendientes.filter(prioridad__gte=70).count(),
        'tareas_terminadas': terminadas.count(),
        'tareas': pendientes,
        'tareas_completadas': terminadas,
        'formulario': formulario,
    }, status=400)


@login_required
def editar_tarea(request, tarea_id):
    tarea = get_object_or_404(Tarea, pk=tarea_id, usuario=request.user)
    formulario = TareaForm(request.POST or None, instance=tarea)
    if request.method == 'POST' and formulario.is_valid():
        formulario.save()
        messages.success(request, 'Tarea actualizada correctamente.')
        return redirect('panel')
    return render(request, 'web/editar_tarea.html', {
        'formulario': formulario, 'tarea': tarea,
    })


@login_required
@require_POST
def cambiar_estado(request, tarea_id):
    tarea = get_object_or_404(Tarea, pk=tarea_id, usuario=request.user)
    tarea.completada = not tarea.completada
    tarea.save()
    messages.success(request, 'Estado de la tarea actualizado.')
    return redirect('panel')


@login_required
@require_POST
def eliminar_tarea(request, tarea_id):
    tarea = get_object_or_404(Tarea, pk=tarea_id, usuario=request.user)
    tarea.delete()
    messages.success(request, 'Tarea eliminada.')
    return redirect('panel')
