from django.contrib import admin
from .models import Pelicula, Resena

@admin.register(Pelicula)
class PeliculaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'anio')  # columnas que se muestran en la lista

@admin.register(Resena)
class ResenaAdmin(admin.ModelAdmin):
    list_display = ('pelicula', 'comentario', 'rating')  # columnas visibles en admin