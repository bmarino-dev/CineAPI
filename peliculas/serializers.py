from rest_framework import serializers
from .models import Resena, Pelicula

class PeliculaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pelicula
        fields = ["id", "titulo", "director", "genero", "anio", "promedio_rating"]
        
class ResenaSerializer(serializers.ModelSerializer):
    #
    usuario = serializers.PrimaryKeyRelatedField(read_only=True)
    
    
    class Meta:
            model = Resena
            fields = ["id", "pelicula", "usuario", "comentario", "rating", "fecha"]
            read_only_fields = ('usuario', 'fecha',)
    
    #reescribimos el metodo create original para ingresar automaticamente el usuario que esta haciendo la petición a la base de datos 
    def create(self,validated_data):
        request = self.context.get("request")
        if request and hasattr(request, "user"):
            validated_data["usuario"] = request.user
        return super().create(validated_data)
        
        