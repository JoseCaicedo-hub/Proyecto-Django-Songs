from django.contrib import admin
from .models import Cancion

@admin.register(Cancion)
class CancionAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'artista', 'album', 'genero', 'fecha_lanzamiento')
    search_fields = ('titulo', 'artista')
    list_filter = ('genero',)