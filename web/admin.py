from django.contrib import admin
from .models import Tarea


@admin.register(Tarea)
class TareaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'usuario', 'dias_restantes', 'dificultad',
                    'horas_estimadas', 'prioridad', 'completada')
    list_filter = ('completada',)
    search_fields = ('nombre', 'usuario__username')
