from django.contrib import admin

from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    """Configuración del modelo Post en el panel /admin/."""

    # Columnas que se ven en el listado de posts
    list_display = ("titulo", "autor", "estado", "fecha_creacion")
    # Filtros en la barra lateral
    list_filter = ("estado", "autor")
    # Buscador por título y contenido
    search_fields = ("titulo", "contenido")
    # Permite cambiar el estado sin entrar a cada post
    list_editable = ("estado",)
