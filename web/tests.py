from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from .difuso import calcular_prioridad, clasificar_prioridad
from .models import Tarea


class SmartTareasTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.usuario = get_user_model().objects.create_user(
            username='alumno', password='ClaveParaPruebas123!'
        )
        cls.otro = get_user_model().objects.create_user(
            username='otro', password='ClaveParaPruebas456!'
        )

    def test_paginas_publicas(self):
        for nombre in ['inicio', 'login']:
            self.assertEqual(self.client.get(reverse(nombre)).status_code, 200)

    def test_panel_sin_sesion_envia_a_login(self):
        self.assertRedirects(self.client.get(reverse('panel')), '/login/?next=/panel/')

    def test_login_correcto(self):
        respuesta = self.client.post(reverse('login'), {
            'usuario': 'alumno', 'password': 'ClaveParaPruebas123!'
        })
        self.assertRedirects(respuesta, reverse('panel'))
        self.assertContains(self.client.get(reverse('panel')), 'Bienvenido, alumno')

    def test_login_incorrecto(self):
        respuesta = self.client.post(reverse('login'), {
            'usuario': 'alumno', 'password': 'incorrecta'
        })
        self.assertContains(respuesta, 'Usuario o contraseña incorrectos.')

    def test_login_next_no_permite_redireccion_externa(self):
        respuesta = self.client.post(reverse('login'), {
            'usuario': 'alumno', 'password': 'ClaveParaPruebas123!',
            'next': 'https://otro-sitio.example/'
        })
        self.assertRedirects(respuesta, reverse('panel'))

    def test_salir_es_post_y_cierra_sesion(self):
        self.client.force_login(self.usuario)
        self.assertEqual(self.client.get(reverse('salir')).status_code, 405)
        self.assertRedirects(self.client.post(reverse('salir')), reverse('login'))
        self.assertRedirects(self.client.get(reverse('panel')), '/login/?next=/panel/')

    def test_agregar_desde_panel_guarda_en_bd_y_calcula_prioridad(self):
        self.client.force_login(self.usuario)
        respuesta = self.client.post(reverse('agregar_tarea'), {
            'nombre': 'Proyecto final', 'dias_restantes': 2,
            'dificultad': 8, 'horas_estimadas': 7,
        })
        self.assertRedirects(respuesta, reverse('panel'))
        tarea = Tarea.objects.get(usuario=self.usuario)
        self.assertEqual(tarea.prioridad, calcular_prioridad(2, 8, 7))
        self.assertContains(self.client.get(reverse('panel')), 'Proyecto final')

    def test_los_campos_se_validan(self):
        self.client.force_login(self.usuario)
        respuesta = self.client.post(reverse('agregar_tarea'), {
            'nombre': 'Fuera de rango', 'dias_restantes': 25,
            'dificultad': 0, 'horas_estimadas': 100,
        })
        self.assertEqual(respuesta.status_code, 400)
        self.assertEqual(Tarea.objects.count(), 0)

    def test_editar_recalcula_la_prioridad(self):
        self.client.force_login(self.usuario)
        tarea = Tarea.objects.create(usuario=self.usuario, nombre='Antes',
                                    dias_restantes=14, dificultad=2, horas_estimadas=1)
        prioridad_anterior = tarea.prioridad
        respuesta = self.client.post(reverse('editar_tarea', args=[tarea.id]), {
            'nombre': 'Después', 'dias_restantes': 0,
            'dificultad': 9, 'horas_estimadas': 9,
        })
        self.assertRedirects(respuesta, reverse('panel'))
        tarea.refresh_from_db()
        self.assertEqual(tarea.nombre, 'Después')
        self.assertGreater(tarea.prioridad, prioridad_anterior)

    def test_terminar_y_volver_a_pendientes(self):
        self.client.force_login(self.usuario)
        tarea = Tarea.objects.create(usuario=self.usuario, nombre='Leer',
                                    dias_restantes=2, dificultad=5, horas_estimadas=3)
        self.client.post(reverse('cambiar_estado', args=[tarea.id]))
        tarea.refresh_from_db()
        self.assertTrue(tarea.completada)
        self.client.post(reverse('cambiar_estado', args=[tarea.id]))
        tarea.refresh_from_db()
        self.assertFalse(tarea.completada)

    def test_borrar(self):
        self.client.force_login(self.usuario)
        tarea = Tarea.objects.create(usuario=self.usuario, nombre='Borrar',
                                    dias_restantes=3, dificultad=4, horas_estimadas=2)
        self.client.post(reverse('eliminar_tarea', args=[tarea.id]))
        self.assertFalse(Tarea.objects.filter(pk=tarea.id).exists())

    def test_otro_usuario_no_puede_ver_o_modificar_tareas_ajenas(self):
        tarea = Tarea.objects.create(usuario=self.otro, nombre='Privada',
                                    dias_restantes=1, dificultad=8, horas_estimadas=7)
        self.client.force_login(self.usuario)
        self.assertNotContains(self.client.get(reverse('panel')), 'Privada')
        self.assertEqual(self.client.get(reverse('editar_tarea', args=[tarea.id])).status_code, 404)
        for nombre in ['cambiar_estado', 'eliminar_tarea']:
            self.assertEqual(self.client.post(reverse(nombre, args=[tarea.id])).status_code, 404)
        self.assertTrue(Tarea.objects.filter(pk=tarea.id, completada=False).exists())

    def test_acciones_no_cambian_datos_por_get(self):
        self.client.force_login(self.usuario)
        tarea = Tarea.objects.create(usuario=self.usuario, nombre='Ejemplo',
                                    dias_restantes=3, dificultad=5, horas_estimadas=2)
        for nombre in ['agregar_tarea', 'cambiar_estado', 'eliminar_tarea']:
            args = [tarea.id] if nombre != 'agregar_tarea' else []
            self.assertEqual(self.client.get(reverse(nombre, args=args)).status_code, 405)
        self.assertTrue(Tarea.objects.filter(pk=tarea.id, completada=False).exists())

    def test_reglas_difusas(self):
        alta = calcular_prioridad(0, 9, 9)
        baja = calcular_prioridad(14, 1, 1)
        self.assertGreater(alta, baja)
        self.assertEqual(clasificar_prioridad(alta), 'Alta')
        self.assertEqual(clasificar_prioridad(baja), 'Baja')
