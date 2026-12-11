# Migración inicial de las tareas de SmartTareas.
from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]

    operations = [
        migrations.CreateModel(
            name='Tarea',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nombre', models.CharField(max_length=160)),
                ('dias_restantes', models.PositiveSmallIntegerField(validators=[MinValueValidator(0), MaxValueValidator(14)])),
                ('dificultad', models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(10)])),
                ('horas_estimadas', models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(10)])),
                ('prioridad', models.PositiveSmallIntegerField(default=0)),
                ('completada', models.BooleanField(default=False)),
                ('creada', models.DateTimeField(auto_now_add=True)),
                ('usuario', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='tareas', to=settings.AUTH_USER_MODEL)),
            ],
            options={'ordering': ['completada', '-prioridad', 'creada']},
        ),
    ]
