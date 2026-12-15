from django.db import models


class Post(models.Model):
    class Estado(models.TextChoices):
        BORRADOR = "borrador", "Borrador"
        PUBLICADO = "publicado", "Publicado"
        ARCHIVADO = "archivado", "Archivado"

    titulo = models.CharField(max_length=100)
    contenido = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(
        max_length=20,
        choices=Estado.choices,
        default=Estado.BORRADOR
    )
    autor = models.CharField( max_length=100 , default="Sin autor")
    imagen = models.ImageField(upload_to="posts/",null=True, blank=True)

    class Meta:
        ordering = ["-fecha_creacion"]
        verbose_name_plural = "Posteos"

    def __str__(self):
        return self.titulo


