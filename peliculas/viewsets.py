from django_filters.rest_framework import DjangoFilterBackend
from .models import Pelicula, Resena
from rest_framework import viewsets, permissions, filters
from .serializers import PeliculaSerializer, ResenaSerializer


class PeliculaViewSet(viewsets.ModelViewSet):
    queryset = Pelicula.objects.all()
    serializer_class = PeliculaSerializer
    
    #filtros de busqueda exacta, parcial y orden
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    
    filterset_fields = ["genero", "director", "anio"]
    search_fields = ["titulo"]
    ordering_fields = ["anio", "promedio_rating"]
    
    
class IsOwnerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        #permitimos metodos seguros
        if request.method in permissions.SAFE_METHODS:
            return True
        #solo el propietario de la reseña puede modificarla/eliminarla
        return obj.usuario == request.user    
    
    
    
    

class ResenaViewSet(viewsets.ModelViewSet):
    queryset = Resena.objects.all()
    serializer_class = ResenaSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]

    #rescribimos la funcion get_queryset para devolver las resenas de la pelicula especifica
    def get_queryset(self):
        queryset = Resena.objects.all() 
        pelicula_id = self.request.query_params.get("pelicula_id")
        if pelicula_id:
            try:
                pelicula_id_int = int(pelicula_id)
            except:
                return Resena.objects.none()
            return self.queryset.filter(pelicula_id=pelicula_id_int)
        return queryset