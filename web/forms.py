from django import forms
from .models import Tarea


class TareaForm(forms.ModelForm):
    class Meta:
        model = Tarea
        fields = ['nombre', 'dias_restantes', 'dificultad', 'horas_estimadas']
        labels = {
            'nombre': 'Nombre de la tarea',
            'dias_restantes': 'Días para entregar (0 a 14)',
            'dificultad': 'Dificultad (1 a 10)',
            'horas_estimadas': 'Horas estimadas (1 a 10)',
        }
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ejemplo: Proyecto de programación',
                'maxlength': '160',
            }),
            'dias_restantes': forms.NumberInput(attrs={
                'class': 'form-control', 'min': '0', 'max': '14'
            }),
            'dificultad': forms.NumberInput(attrs={
                'class': 'form-control', 'min': '1', 'max': '10'
            }),
            'horas_estimadas': forms.NumberInput(attrs={
                'class': 'form-control', 'min': '1', 'max': '10'
            }),
        }
