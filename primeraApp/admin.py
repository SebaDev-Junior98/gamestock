from django.contrib import admin
from primeraApp.models import Categoria,Videojuego,Plataforma,Movimientos,Comentario,Calificacion
# Register your models here.


#Modelo de Admin Django Tabla Categoria
class CategoriaAdmin(admin.ModelAdmin):
     list_display = ['id','nombre_categoria']


#Modelo de Admin Django Tabla Plataforma
class PlataformaAdmin(admin.ModelAdmin):
     list_display = ['id','nombre_plataforma']

#Modelo de Admin Django Tabla Videojuego
class VideojuegoAdmin(admin.ModelAdmin):
     list_display = ['id','nombre_videojuego','descripcion','precio','stock','categoria','plataforma']

#Modelo de Admin Django Tabla Movimientos
class MovimientosAdmin(admin.ModelAdmin):
     list_display = ['id','videojuego','cantidad','tipo','fecha']

#Modelo de Admin Django Tabla Calificacion
class CalificacionAdmin(admin.ModelAdmin):
    list_display = ['id','puntuacion','fecha']


#Modelo de Admin Django Tabla Comentario 
class ComentarioAdmin(admin.ModelAdmin):
    list_display = ['id','texto','fecha']

#Se registran todas las tablas y columnas al sistema de admin de django
admin.site.register(Categoria,CategoriaAdmin)
admin.site.register(Plataforma,PlataformaAdmin)
admin.site.register(Videojuego,VideojuegoAdmin)
admin.site.register(Movimientos,MovimientosAdmin)
admin.site.register(Calificacion,CalificacionAdmin)
admin.site.register(Comentario,ComentarioAdmin)

     