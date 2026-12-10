from django.contrib import admin
from .models import Post
# Register your models here.

# admin.site.register(Post)

admin.site.site_header = "Administración de Mi Blog"
admin.site.site_title = "Panel del Blog"
admin.site.index_title = "Gestión de contenidos"


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("titulo", "fecha_creacion", "estado")
    search_fields = ("titulo", "contenido", "autor")
    list_filter = ("estado", "fecha_creacion")
    list_editable = ("estado",)

