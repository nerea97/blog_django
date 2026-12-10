# Blog Django

Blog web desarrollado con Django, para la Diplomatura en Inteligencia
Artificial - Python (Coderhouse).

**Autora:** Nerea Onieva

## Descripción

Proyecto Django con la app `posts`, registrada en `INSTALLED_APPS`. El sitio
tiene páginas HTML con herencia de templates, menú de navegación y estilos
CSS propios cargados como archivos estáticos.

Las publicaciones se guardan en una base de datos SQLite mediante el modelo
`Post` y se administran desde el panel de Django (`/admin/`).

## Páginas del sitio

| URL | Página | View | Template |
|---|---|---|---|
| `/` | Inicio | `inicio` | `posts/inicio.html` |
| `/posts/` | Publicaciones (desde la base de datos) | `lista_posts` | `posts/lista_posts.html` |
| `/admin/` | Panel de administración | (admin de Django) | — |
| `/acerca/` | Acerca de | `acerca` | `posts/acerca.html` |

El flujo de cada página es **Ruta → Vista → Template → Estático**:

1. `blog_project/urls.py` incluye las rutas de la app con
   `path('', include('posts.urls'))`.
2. `posts/urls.py` asocia cada URL con una view.
3. Cada view de `posts/views.py` usa `render()` para devolver su template.
4. Los templates extienden de `posts/base.html` con
   `{% extends 'posts/base.html' %}`.
5. `base.html` usa `{% load static %}` y enlaza
   `{% static 'posts/css/estilos.css' %}`.

## Requisitos

- Python 3
- Git

## Instalación

1. Clonar el repositorio:

```bash
git clone https://github.com/nerea97/blog_django.git
```

2. Entrar a la carpeta del proyecto:

```bash
cd blog_django
```

3. Crear el entorno virtual:

```bash
python -m venv venv
```

4. Activar el entorno virtual:

En Windows (CMD):

```bash
venv\Scripts\activate
```

En Windows (PowerShell):

```bash
.\venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
source venv/bin/activate
```

5. Instalar las dependencias:

```bash
pip install -r requirements.txt
```

6. Crear la base de datos aplicando las migraciones:

```bash
python manage.py migrate
```

## Ejecución

Levantar el servidor de desarrollo:

```bash
python manage.py runserver
```

Abrir en el navegador:

```
http://127.0.0.1:8000/
```

Para detener el servidor: `Ctrl + C`.

## Modelo Post

El modelo `Post` está en `posts/models.py` y tiene estos campos:

| Campo | Tipo | Descripción |
|---|---|---|
| `titulo` | `CharField` | Título del post. |
| `contenido` | `TextField` | Texto de la publicación. |
| `autor` | `ForeignKey` a `User` | Usuario que escribió el post. |
| `fecha_creacion` | `DateTimeField(auto_now_add=True)` | Se completa sola al crear el post. |
| `estado` | `CharField` con `choices` | `borrador`, `publicado` o `archivado`. |

El método `__str__` devuelve el título, así cada post se reconoce fácilmente
en el admin.

La página `/posts/` consulta los posts con el ORM:

```python
Post.objects.filter(estado="publicado").order_by("-fecha_creacion")
```

Solo se muestran los posts con estado **Publicado**, del más reciente al más
antiguo. La página de inicio muestra los 3 últimos.

## Panel de administración

1. Crear un superusuario (solo la primera vez):

```bash
python manage.py createsuperuser
```

Pide nombre de usuario, email y contraseña. Al escribir la contraseña no se
ven los caracteres: es normal.

2. Levantar el servidor y entrar a:

```
http://127.0.0.1:8000/admin/
```

3. Iniciar sesión con el superusuario y entrar a **Posts → Agregar post**.
Completar título, contenido, autor y estado, y guardar.

El listado del admin (`PostAdmin` en `posts/admin.py`) muestra las columnas
título, autor, estado y fecha de creación, permite filtrar por estado y autor,
buscar por título o contenido y cambiar el estado directamente desde la lista.

> La base de datos `db.sqlite3` está en `.gitignore`, así que no se sube al
> repositorio. Quien clone el proyecto debe ejecutar `migrate`, crear su propio
> superusuario y cargar sus posts desde el admin.

## Estructura del proyecto

```
blog_django/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── blog_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── posts/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── migrations/
    │   ├── __init__.py
    │   └── 0001_initial.py
    ├── models.py
    ├── tests.py
    ├── urls.py
    ├── views.py
    ├── templates/
    │   └── posts/
    │       ├── base.html
    │       ├── inicio.html
    │       ├── lista_posts.html
    │       └── acerca.html
    └── static/
        └── posts/
            └── css/
                └── estilos.css
```

## Configuración

En `blog_project/settings.py`:

- La app `posts` está registrada en `INSTALLED_APPS` como
  `'posts.apps.PostsConfig'`.
- El idioma es español de Argentina: `LANGUAGE_CODE = 'es-ar'`.
- La zona horaria es `TIME_ZONE = 'America/Argentina/Buenos_Aires'`.

## Aplicaciones

- **posts:** aplicación que maneja las páginas y publicaciones del blog.

## Archivos ignorados

El archivo `.gitignore` evita subir al repositorio el entorno virtual
(`venv/`), los archivos temporales de Python (`__pycache__/`, `*.pyc`),
las variables privadas (`.env`) y la base de datos local (`db.sqlite3`).