from django.shortcuts import render

from .models import Post


def inicio(request):
    """Página de inicio: muestra los 3 últimos posts publicados."""
    ultimos_posts = Post.objects.filter(estado="publicado").order_by(
        "-fecha_creacion"
    )[:3]
    context = {"ultimos_posts": ultimos_posts}
    return render(request, "posts/inicio.html", context)


def acerca(request):
    """Página con información sobre la autora y el sitio."""
    return render(request, "posts/acerca.html")


def lista_posts(request):
    """Lista de publicaciones: consulta los posts publicados con el ORM."""
    posts = Post.objects.filter(estado="publicado").order_by("-fecha_creacion")
    context = {
        "posts": posts
    }
    return render(request, "posts/lista_posts.html", context)
