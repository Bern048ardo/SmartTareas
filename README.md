# SmartTareas - Django con registro de tareas y lógica difusa

Proyecto de Desarrollo de Sistemas Inteligentes. Es una aplicación web creada con Django y Bootstrap: cada usuario inicia sesión y registra sus propias tareas sin usar el administrador.

## Funciones principales

- Inicio, login, panel y administrador de Django.
- Registrar tareas con nombre, días restantes (0–14), dificultad (1–10) y horas estimadas (1–10).
- Prioridad automática de 0 a 100 calculada con un **sistema difuso Sugeno de orden cero**: tres conjuntos lingüísticos por variable y 27 reglas. Una salida de 0–39 es Baja, 40–69 Media, 70–100 Alta.
- Mostrar tareas pendientes de mayor a menor prioridad; editar, terminar, reabrir y eliminar.
- Los datos se guardan en SQLite y cada usuario solo ve sus propias tareas.
- `/admin/` se usa para administrar usuarios; **no hace falta** para agregar tareas.

## Ejecutar en Windows (VS Code / PowerShell)

Abre la carpeta `mi_sitio`, donde está `manage.py`. Si ya tienes un entorno virtual en la carpeta anterior, actívalo con `..\venv\Scripts\Activate.ps1`. Si está dentro de `mi_sitio`, utiliza `.\venv\Scripts\Activate.ps1`.

```powershell
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Copia las direcciones directamente en el navegador:

```text
http://127.0.0.1:8000/
http://127.0.0.1:8000/login/
http://127.0.0.1:8000/panel/
http://127.0.0.1:8000/admin/
```

Si todavía no existe un administrador, créalo con `python manage.py createsuperuser`. Si ya tienes uno, no necesitas crearlo de nuevo. Para crear usuarios normales: `/admin/` -> Usuarios -> Agregar, sin darles permisos de personal.

## Actualización desde tu SmartTareas anterior

1. **Haz una copia de seguridad** de tu carpeta `mi_sitio`.
2. Descomprime `SmartTareas_Actualizacion_Tareas.zip`.
3. Copia su contenido desde `mi_sitio/` a **tu carpeta original** `mi_sitio/`, combinando archivos y reemplazando los que tengan el mismo nombre.
4. Conserva tu archivo `db.sqlite3`, tu carpeta `.git` y tu entorno virtual. **No reemplaces ni borres estos archivos.**
5. Desde la carpeta original `mi_sitio`, ejecuta:

```powershell
python manage.py migrate
python manage.py test
python manage.py runserver
```

Si ya habías creado tu cuenta de Django, **seguirás usando el mismo nombre y contraseña**, pues mantenemos tu base de datos original.

## Agregar tareas

1. Entra a `/login/` con tu usuario.
2. En `/panel/` llena el formulario **Agregar tarea** y haz clic en **Guardar tarea**.
3. SmartTareas mostrará la tarea con su prioridad calculada.
4. Desde la misma tabla puedes **Editar**, **Terminar** o **Eliminar**.

Los días restantes se escriben manualmente: no se actualizan de forma automática con el calendario en esta versión.

## Código importante

- `web/models.py`: modelo `Tarea` y almacenamiento en base de datos.
- `web/forms.py`: formulario que valida los campos.
- `web/difuso.py`: funciones de pertenencia y 27 reglas difusas.
- `web/views.py`: panel y operaciones sobre tareas.
- `web/urls.py`: rutas.
- `web/templates/web/panel.html`: formulario y listado de tareas.
- `web/migrations/0001_initial.py`: tabla nueva de tareas al ejecutar `migrate`.
- `web/tests.py`: pruebas de login, tareas, permisos y cálculo difuso.

## GitHub

Tu `db.sqlite3` se queda en tu computadora, no se sube a GitHub. Después de probar los cambios, en tu repositorio existente:

```powershell
git add .
git commit -m "Agregar registro de tareas y calculo de prioridad difusa"
git push
```

Si `git push` falla porque no existe un repositorio remoto, primero tendrás que configurar `origin`.

## Avisos

- Proyecto local para fines escolares. Si lo publicas en internet, debes configurar correctamente `DEBUG`, `ALLOWED_HOSTS`, `SECRET_KEY`, HTTPS y un servicio para el servidor.
- Bootstrap se carga por CDN; requiere internet para el diseño.
- Para publicar una versión con licencia copyleft, incorpora un archivo de licencia compatible, como AGPL-3.0, según los requisitos de tu proyecto.
