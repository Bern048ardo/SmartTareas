from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from .difuso import calcular_prioridad, clasificar_prioridad


class Tarea(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='tareas'
    )
    nombre = models.CharField(max_length=160)
    dias_restantes = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(14)]
    )
    dificultad = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(10)]
    )
    horas_estimadas = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(10)]
    )
    prioridad = models.PositiveSmallIntegerField(default=0)
    completada = models.BooleanField(default=False)
    creada = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['completada', '-prioridad', 'creada']

    def save(self, *args, **kwargs):
        self.prioridad = calcular_prioridad(
            self.dias_restantes, self.dificultad, self.horas_estimadas
        )
        super().save(*args, **kwargs)

    @property
    def prioridad_texto(self):
        return clasificar_prioridad(self.prioridad)

    def __str__(self):
        return self.nombre
