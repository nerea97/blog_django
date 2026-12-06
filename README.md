# Blog Django

Proyecto base de un blog web desarrollado con Django, para la Diplomatura en
Inteligencia Artificial - Python (Coderhouse), Preentrega 7.

**Autora:** Nerea Onieva

## Descripción

Este repositorio contiene la estructura inicial de un proyecto Django para
construir un blog. Incluye la configuración base del proyecto `blog_project`
y una aplicación llamada `posts`, registrada en `INSTALLED_APPS`.

En esta etapa todavía no hay modelos, vistas ni templates propios: el objetivo
es dejar preparada una base ordenada para las próximas entregas.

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
    │   └── __init__.py
    ├── models.py
    ├── tests.py
    └── views.py
```

## Configuración

En `blog_project/settings.py`:

- La app `posts` está registrada en `INSTALLED_APPS` como
  `'posts.apps.PostsConfig'`.
- El idioma es español de Argentina: `LANGUAGE_CODE = 'es-ar'`.
- La zona horaria es `TIME_ZONE = 'America/Argentina/Buenos_Aires'`.

## Aplicaciones

- **posts:** aplicación inicial para manejar las publicaciones del blog.

## Archivos ignorados

El archivo `.gitignore` evita subir al repositorio el entorno virtual
(`venv/`), los archivos temporales de Python (`__pycache__/`, `*.pyc`),
las variables privadas (`.env`) y la base de datos local (`db.sqlite3`).