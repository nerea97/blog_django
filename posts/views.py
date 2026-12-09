from django.shortcuts import render

# Posts de ejemplo (todavía sin base de datos, se guardan en memoria)
POSTS = [
    {
        "titulo": "Primeros pasos con Python",
        "contenido": "Cómo empezar a programar con Python desde cero.",
        "tags": ["Python", "Principiantes"],
    },
    {
        "titulo": "Cómo la IA puede optimizar procesos logísticos",
        "contenido": "Ideas para aplicar IA en el picking y el despacho.",
        "tags": ["IA", "Automatización", "Logística"],
    },
    {
        "titulo": "Organizando datos con diccionarios",
        "contenido": "Los diccionarios guardan datos con pares clave-valor.",
        "tags": ["Python", "Diccionarios"],
    },
]


def inicio(request):
    """Página de inicio del blog."""
    return render(request, "posts/inicio.html")


def acerca(request):
    """Página con información sobre la autora y el sitio."""
    return render(request, "posts/acerca.html")


def lista_posts(request):
    """Página que muestra la lista de publicaciones."""
    return render(request, "posts/lista_posts.html", {"posts": POSTS})
