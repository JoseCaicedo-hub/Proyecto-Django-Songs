from django.db import models
from django.contrib.auth.models import User

class Cancion(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    titulo = models.CharField(max_length=200)
    artista = models.CharField(max_length=200)
    album = models.CharField(max_length=200, blank=True, null=True)
    genero = models.CharField(max_length=100, blank=True, null=True)
    favorita = models.BooleanField(default=False)
    fecha_lanzamiento = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.titulo} - {self.artista}"

    class Meta:
        ordering = ['-created_at']