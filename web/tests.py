from django.test import TestCase
from django.urls import reverse


class PaginasTest(TestCase):
    def test_las_tres_paginas_cargan(self):
        for nombre in ['inicio', 'login', 'panel']:
            respuesta = self.client.get(reverse(nombre))
            self.assertEqual(respuesta.status_code, 200)

    def test_panel_tiene_datos_de_python(self):
        respuesta = self.client.get(reverse('panel'))
        self.assertIn('tareas_pendientes', respuesta.context)
        self.assertIn('tareas_urgentes', respuesta.context)

    def test_acceso_demostracion(self):
        respuesta = self.client.post(reverse('login'), {'nombre': 'Alumno'})
        self.assertRedirects(respuesta, reverse('panel'))
