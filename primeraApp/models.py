from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
import os
from primeraApp.choices import TIPO_MOVIMIENTOS


#Crear la Clase Categoria
class Plataforma(models.Model):
    nombre_plataforma = models.CharField(max_length=200,verbose_name="nombre de la plataforma")


    creado = models.DateTimeField(default=timezone.now,editable=False)



    def generarNombre1(instance,filename):
        extension = os.path.splitext(filename)[1][1:]
        ruta = 'listar_plataforma'
        fecha = timezone.now().strftime("%d%m%Y_%H%M%S")
        nombre =  "{}.{}".format(fecha,extension)
        return  os.path.join(ruta,nombre)
    foto = models.ImageField(upload_to=generarNombre1,null=True,blank=True)

    def __str__(self):
        return f"Plataforma : {self.nombre_plataforma}"
    
    class Meta:
        db_table = 'plataforma'
        verbose_name = 'Plaforma'
        verbose_name_plural = 'Plataformas'



#Crear la Clase Categoria
class Categoria(models.Model):
    nombre_categoria = models.CharField(max_length=200,verbose_name="nombre de la categoria")

    creado = models.DateTimeField(default=timezone.now,editable=False)

    def __str__(self):
        return  f"Categoria: {self.nombre_categoria}"
    
   


    class Meta :
        db_table = 'categoria'
        verbose_name ='Categoria'
        verbose_name_plural = 'Categorias'

#Crear la Clase Videojuego
class Videojuego(models.Model):
    nombre_videojuego  = models.CharField(max_length=200,verbose_name="nombre del videojuego")
    descripcion = models.CharField(max_length=200,verbose_name="descripcion del videojuego")
    precio = models.IntegerField(verbose_name="Precio del videojuego",blank=True,null=True)
    stock = models.IntegerField(verbose_name="stock del producto",blank=True,null=True)
    categoria = models.ForeignKey(Categoria,null=False,on_delete=models.CASCADE,verbose_name="categoria")
    plataforma = models.ForeignKey(Plataforma,null=False,on_delete=models.CASCADE,verbose_name="plataforma")

    creado = models.DateTimeField(default=timezone.now,editable=False)

    def generarNombre2(instance,filename):
        extension = os.path.splitext(filename)[1][1:]
        ruta = 'listar_videojuegos'
        fecha = timezone.now().strftime("%d%m%Y_%H%M%S")
        nombre =  "{}.{}".format(fecha,extension)
        return  os.path.join(ruta,nombre)
    foto = models.ImageField(upload_to=generarNombre2,null=True,blank=True)
    


    def __str__(self):
        return f"Videojuego  {self.categoria} - {self.plataforma} - {self.precio} - {self.stock}"
    
   

    class Meta:
        db_table = 'videojuego'
        verbose_name = 'Videojuego'
        verbose_name_plural = "Videojuegos"


#Crear la Clase Movimientos
class Movimientos(models.Model):
    videojuego = models.ForeignKey(Videojuego,null=False,on_delete=models.CASCADE,verbose_name="videojuego")
    cantidad = models.IntegerField(verbose_name="cantidad de movimientos en el inventario",blank=True,null=True)
    tipo = models.CharField(max_length=200,choices=TIPO_MOVIMIENTOS,verbose_name="tipo de movimiento",blank=True, null=True)
    fecha = models.DateField(verbose_name="Fecha de Movimiento",auto_now_add=True)


    creado = models.DateTimeField(default=timezone.now,editable=False)


    def __str__(self):
        return f"Movimiento del : {self.videojuego} - {self.cantidad} - {self.tipo} - {self.fecha}"
    

    class Meta:
        db_table = 'movimientos'
        verbose_name = 'Movimiento'
        verbose_name_plural = 'Movimientos'


#Crear la clase Calificacion
class Calificacion(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    puntuacion = models.PositiveIntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(10)
        ]
    )
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Calificación de {self.usuario.username}: {self.puntuacion}"

    class Meta:
        db_table = 'calificacion'
        verbose_name = 'Calificacion'
        verbose_name_plural = 'Calificaciones'

#Crear la clase Comentario

class Comentario(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    texto = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.texto
    
    class Meta:
        db_table = 'comentario'
        verbose_name = 'Comentario'
        verbose_name_plural = 'Comentarios'
        ordering = ['-fecha']

