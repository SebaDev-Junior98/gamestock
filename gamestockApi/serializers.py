from rest_framework import serializers
from primeraApp.models import Videojuego,Categoria,Plataforma,Comentario,Movimientos

class VideojuegoSerializar(serializers.ModelSerializer):
    class Meta:
        model  = Videojuego
        fields = '__all__'


class PlataformaSerializar(serializers.ModelSerializer):
    class Meta:
        model = Plataforma
        fields = '__all__'

class CategoriaSerializar(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = '__all__'

class ComentarioSerializar(serializers.ModelSerializer):
    class Meta:
        model = Comentario
        fields = '__all__'

class MovimientosSerializar(serializers.ModelSerializer):
    class Meta:
        model = Movimientos
        fields = '__all__'

