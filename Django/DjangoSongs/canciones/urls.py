from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_canciones, name='lista_canciones'),
    path('crear/', views.crear_cancion, name='crear_cancion'),
    path('editar/<int:id>/', views.editar_cancion, name='editar_cancion'),
    path('eliminar/<int:id>/', views.eliminar_cancion, name='eliminar_cancion'),
]