from rest_framework import routers
from.viewsets import ResenaViewSet, PeliculaViewSet
from django.urls import path, include


#router de pelicula
router = routers.DefaultRouter()

router.register(r"peliculas", PeliculaViewSet, basename="peliculas")
router.register(r"resenas", ResenaViewSet, basename="resenas")




urlpatterns = [
    path("", include(router.urls)),
]