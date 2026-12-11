from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('login/', views.login, name='login'),
    path('panel/', views.panel, name='panel'),
    path('salir/', views.salir, name='salir'),
    path('tareas/agregar/', views.agregar_tarea, name='agregar_tarea'),
    path('tareas/<int:tarea_id>/editar/', views.editar_tarea, name='editar_tarea'),
    path('tareas/<int:tarea_id>/estado/', views.cambiar_estado, name='cambiar_estado'),
    path('tareas/<int:tarea_id>/eliminar/', views.eliminar_tarea, name='eliminar_tarea'),
]
