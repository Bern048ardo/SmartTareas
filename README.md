# SmartTareas - Primera aplicación web con Django

Proyecto de la materia **Desarrollo de sistemas inteligentes**.

Esta primera entrega contiene tres páginas hechas con Django y Bootstrap:
- `/` página de inicio.
- `/login/` formulario de acceso **de demostración**.
- `/panel/` panel con información de tareas enviada desde Python.

La lógica difusa todavía no está implementada. Después se agregará con tres entradas: días restantes, dificultad y horas estimadas, para calcular la prioridad de las tareas.

## Requisitos

- Python 3 (recomendado 3.12 o 3.13)
- Visual Studio Code
- Acceso a Internet para instalar Django y cargar Bootstrap por CDN

## Cómo ejecutarlo en Windows (terminal de VS Code)

1. Abre en VS Code la carpeta `mi_sitio` (donde está `manage.py`).
2. Abre la terminal: **Terminal > Nuevo terminal**.
3. Crea el entorno virtual:

   ```powershell
   py -m venv venv
   ```

4. Actívalo en PowerShell:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

   Si PowerShell bloquea la activación, ejecuta en esa terminal:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\venv\Scripts\Activate.ps1
   ```

   Si usas la terminal **CMD** en lugar de PowerShell, utiliza `venv\Scripts\activate.bat`.

5. Instala las dependencias:

   ```powershell
   python -m pip install -r requirements.txt
   ```

6. Crea las tablas básicas de Django para las sesiones:

   ```powershell
   python manage.py migrate
   ```

7. Inicia el servidor:

   ```powershell
   python manage.py runserver
   ```

8. Abre http://127.0.0.1:8000/ en tu navegador.

Para detener el servidor, presiona `Ctrl + C` en la terminal.

## Direcciones para probar

- Inicio: http://127.0.0.1:8000/
- Login: http://127.0.0.1:8000/login/
- Panel: http://127.0.0.1:8000/panel/

Para revisar los datos que llegan desde Python, abre `web/views.py`, busca la función `panel`, cambia los valores de `tareas_pendientes` o `tareas_urgentes` y actualiza la página del navegador.

## Archivos principales

```text
mi_sitio/
├── config/
│   ├── settings.py
│   └── urls.py
├── web/
│   ├── templates/web/
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── login.html
│   │   └── panel.html
│   ├── static/web/css/estilos.css
│   ├── views.py
│   └── urls.py
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Entrega en GitHub

Este archivo comprimido incluye el historial local de **tres commits**. Para subirlo:

1. Crea en GitHub un repositorio vacío llamado `SmartTareas` (sin README ni .gitignore automático).
2. Abre la terminal de VS Code en `mi_sitio` y configura la identidad de Git que usarás después:

   ```bash
   git config user.name "Tu nombre"
   git config user.email "tu-correo-de-github"
   ```

   Los tres commits que vienen en el archivo tienen un correo local de ejemplo. Aun así, cuentan como commits en el historial del repositorio; para que GitHub los asocie a tu perfil, el correo de autor debe coincidir con uno verificado en tu cuenta.

3. Conecta el repositorio remoto (reemplaza `TU_USUARIO`):

   ```bash
   git branch -M main
   git remote add origin https://github.com/TU_USUARIO/SmartTareas.git
   git push -u origin main
   ```

4. Copia el enlace de tu repositorio y entrégalo al profesor.

Puedes verificar los commits con `git log --oneline`.

## Notas importantes

- El acceso de demostración solo guarda el nombre en la sesión. **No** verifica usuarios ni contraseñas. No debe usarse como autenticación real.
- Las cifras del panel y las prioridades de ejemplo se enviaron desde `web/views.py`; todavía no son resultados de lógica difusa.
- `DEBUG=True` y la clave local de desarrollo no son aptos para publicar el sitio en producción.
- La licencia prevista para el proyecto final es **GNU AGPLv3**. Antes de distribuirlo formalmente, se debe incluir el texto completo de la licencia: https://www.gnu.org/licenses/agpl-3.0.txt
- Si el profesor entregó archivos HTML específicos, se pueden colocar en `web/templates/web/` conservando las etiquetas `{% url %}`, `{% csrf_token %}` y los nombres de las variables del contexto.
