from django.conf import settings
from django.db import models


class Post(models.Model):
    """Publicación del blog guardada en la base de datos."""

    # Estados posibles de un post (los mismos que usábamos en la tupla
    # estados_post de los módulos anteriores)
    BORRADOR = "borrador"
    PUBLICADO = "publicado"
    ARCHIVADO = "archivado"
    ESTADOS = [
        (BORRADOR, "Borrador"),
        (PUBLICADO, "Publicado"),
        (ARCHIVADO, "Archivado"),
    ]

    titulo = models.CharField("título", max_length=200)
    contenido = models.TextField("contenido")
    # El autor es un usuario del sistema (por ejemplo, el superusuario)
    autor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="posts",
        verbose_name="autor",
    )
    # Se completa automáticamente al crear el post
    fecha_creacion = models.DateTimeField("fecha de creación", auto_now_add=True)
    estado = models.CharField(
        "estado", max_length=10, choices=ESTADOS, default=BORRADOR
    )

    class Meta:
        ordering = ["-fecha_creacion"]
        verbose_name = "post"
        verbose_name_plural = "posts"

    def __str__(self):
        return self.titulo
