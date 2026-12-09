from django.urls import path

from . import views

# Nombre de la app para usar rutas como {% url 'posts:inicio' %}
app_name = "posts"

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("posts/", views.lista_posts, name="lista_posts"),
    path("acerca/", views.acerca, name="acerca"),
]
