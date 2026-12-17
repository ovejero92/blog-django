from django.contrib import admin
from .models import Post #, Usuario
# Register your models here.

# admin.site.register(Post)

admin.site.site_header = "Administración de Mi Blog"
admin.site.site_title = "Panel del Blog"
admin.site.index_title = "Gestión de contenidos"


# @admin.register(Usuario)
# class UsuarioAdmin(admin.ModelAdmin):
#     list_display = ("nombre", "email", "fecha_registro")
#     search_fields = ("nombre", "email")


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):

    list_display = (
        "titulo",
        "autor",
        "estado",
        "fecha_creacion",
        "tiene_imagen",
    )

    list_display_links = ("titulo",)

    search_fields = (
        "titulo",
        "contenido",
        "autor",
    )

    list_filter = (
        "estado",
        "fecha_creacion",
    )

    list_editable = ("estado",)

    @admin.display(boolean=True, description="Tiene imagen")
    def tiene_imagen(self, obj):
        return bool(obj.imagen)