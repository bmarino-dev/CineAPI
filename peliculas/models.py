from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db.models import Avg


# Create your models here.
class Pelicula(models.Model):
    
   generos = [("ACCION", "Acción"),("DRAMA", "Drama"),("COMEDIA", "Comedia"),("TERROR", "Terror"),("SCI-FI", "Ciencia Ficción")]

   titulo = models.CharField(max_length=100)
   director = models.CharField(max_length=100)
   genero = models.CharField(max_length=20, choices=generos)
   anio = models.IntegerField()
   promedio_rating = models.FloatField(default=0.0)
   
   #Funcion que actualiza el promedio de la pelicula
   def actualizar_promedio(self):
       promedio = self.resenas.aggregate(promedio = Avg("rating"))["promedio"]
       self.promedio_rating = promedio if promedio else 0.0
       self.save()
   
       
   
   
class Resena(models.Model):
    pelicula = models.ForeignKey("Pelicula", on_delete=models.CASCADE, related_name="resenas")
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    comentario = models.TextField()
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    fecha = models.DateField(auto_now_add=True)
    
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs) 
        self.pelicula.actualizar_promedio()
    
    def update(self, instance, validated_data):
        super().udpate(instance, validated_data)
        self.pelicula.actualizar_promedio()
        
    def delete(self, *args, **kwargs):
        pelicula = self.pelicula
        super().delete(*args, **kwargs)
        pelicula.actualizar_promedio()