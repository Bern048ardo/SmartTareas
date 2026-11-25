from django.shortcuts import redirect, render


def inicio(request):
    return render(request, 'web/index.html')


def login(request):
    # Acceso de demostracion: no es un inicio de sesion seguro.
    if request.method == 'POST':
        nombre = request.POST.get('nombre', '').strip()
        if not nombre:
            return render(request, 'web/login.html', {
                'error': 'Escribe tu nombre para continuar.'
            })
        request.session['nombre_estudiante'] = nombre[:50]
        return redirect('panel')
    return render(request, 'web/login.html')


def panel(request):
    # Datos de ejemplo. Posteriormente se calcularan con la logica difusa.
    contexto = {
        'nombre_estudiante': request.session.get('nombre_estudiante', 'Estudiante'),
        'tareas_pendientes': 4,
        'tareas_urgentes': 2,
        'tareas_terminadas': 3,
        'tareas': [
            {'nombre': 'Proyecto de programacion', 'dias': 2, 'dificultad': 8, 'horas': 7, 'prioridad': 'Alta'},
            {'nombre': 'Examen de matematicas', 'dias': 1, 'dificultad': 9, 'horas': 4, 'prioridad': 'Alta'},
            {'nombre': 'Actividad de ingles', 'dias': 5, 'dificultad': 3, 'horas': 2, 'prioridad': 'Baja'},
        ],
    }
    return render(request, 'web/panel.html', contexto)
