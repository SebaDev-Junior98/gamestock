from django.shortcuts import render
from primeraApp.models import Videojuego, Categoria,Movimientos,Comentario,Plataforma
from django.http import JsonResponse
from gamestockApi.serializers import VideojuegoSerializar,PlataformaSerializar,CategoriaSerializar,ComentarioSerializar,MovimientosSerializar
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
# Create your views here.

def videojuegosApi(request):
    videojuegos = Videojuego.objects.all() #la  variable videojuegos  del modelo Videojuego trae todos los datos de la data
    data = {
        'videojuegos':list(
            videojuegos.values('nombre_videojuego','descripcion','precio','stock','categoria','plataforma') #la data videojeugos que esta dentro de un listado con todo los valores de la data videojuegos

        )
    }
    return JsonResponse(data)#retornando  en un diccionario Json todos los datos ingresados en la data videojuegos como respuesta


@api_view(['GET','POST']) #GET = PEDIR DATOS , POST = OBTENER DATOS
def videojuegos_listado(request):
    if request.method == 'GET': #si el metodo de solicitud del usuario es GET  pedira los datos 
        videojuegos = Videojuego.objects.all()# de la variable videojuegos del modelo Videojuego traera todos los datos 
        serializer = VideojuegoSerializar(videojuegos,many=True) #con la variable de serializador del  Modelo  a serializar Videojuego  serializara todos los datos de la data videojuegos a JSON
        return Response(serializer.data) #retornando como respuesta la data serializada de los datos ingresados del Modelo Videojuego
    
    if request.method == 'POST': #Si el metodo es POST =  agregar datos
        serializer = VideojuegoSerializar(data = request.data) # la variable serializador del Modelo Serializado  Videojuego agrega de la data con una solicitud de data para obtener los datos ingresados
        if serializer.is_valid(): #si el serializador es valido
            serializer.save() #el serilizador  lo guarda
            return Response(serializer.data,status=status.HTTP_201_CREATED)#retornando como respuesta  del serializador la data con un estado de comunicacion HTTP que se ha creado con exito el recurso de la solicitud
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST) #retornando como respuesta  si es que encuentra errores del serializador con el estado de comunicacion HTTP que no se ha creado la solicitud con exito 
    

@api_view(['GET','PUT','DELETE']) #GET  =  PEDIR DATOS DE LA DATA INGRESADOS  , PUT = MODIFICAR , DELETE = ELIMINAR
def videojuegos_detalle(request,pk):
    try: #intentando que la variable videojuego del Modelo Videojuego pida los datos con su Id pk
        videojuego = Videojuego.objects.get(id=pk)
    except Videojuego.DoesNotExist: #exepto que el Modelo videojuegos no ha existido 
        return Response(status=status.HTTP_404_NOT_FOUND) #retorna como respuesta con un estado de comunicacion HTTP que la pagina no se ha encontrado  o no se encuentra
    
    if request.method == 'GET': #si el metodo de solicitud es GET Pedir datos
        serializer = VideojuegoSerializar(videojuego) #de la variable serializador del modelo Videojuego serializado carga la data de la variable del videojuego
        return Response(serializer.data)#retornando como respuesta del serializador  pidiendo los datos de la data ingresados como Diccionario JSON
    if request.method == 'PUT': #si el metodo de solicitud es PUT osea modificar datos
        serializer = VideojuegoSerializar(videojuego,data=request.data)# de la variable serializador del modelo Videojuego serializado carga la variable videojuego con la data con una solicitud de esa data a modificar
        if serializer.is_valid(): #si el serializador es valido
            serializer.save()#el serializador lo guarda
            return Response(serializer.data)#retornando como respuesta el serializador con su data modificada 
        return Response(serializer.errors,status=status.HTTP_404_NOT_FOUND) #retornando como respuesta si es que hay errores en el serializador un estado de comunicacion HTTP que no se ha encontrado la pagina
    
    if request.method == 'DELETE': #si el metodo de solicitud es DELETE osea eliminar datos
        videojuego.delete() #de la variable videojuego lo elimina 
        return Response(status=status.HTTP_204_NO_CONTENT)#retornando como respuesta con un estado de comunicacion HTTP que el recurso no  tiene contenido porque ya no existe 







def plataformaApi(request):
    plataformas = Plataforma.objects.all() #de la variable plataoformas del Modelo Plataforma trae todos los datos de la data ingresados 
    data = { 
        'plataformas':list( # de la data plataformas que esta dentro de una lista o listado  de la plataforma trae los valores  de la Data plataformas ingresados
            plataformas.values('nombre_plataforma')

        )
    }
    return JsonResponse(data)#retornando como respuesta la data con los datos ingresados en el Sistema como Diccionario Json


@api_view(['GET','POST'])#GET  = Pedir datos , POST para agregar datos
def plataforma_listado(request):
    if request.method == 'GET': #si el metodo de solicitud es GET pedir datos 
        plataformas = Plataforma.objects.all()#de la variable platadormas del Modelo Plataforma traera todos los datos 
        serializer = PlataformaSerializar(plataformas,many=True)#el serializador del Modelo plataforma a serializar de la la data plataformas pide todos los datos
        return Response(serializer.data)#retornando como respuesta del serializador la data de los datos ingresados como Diccionario JSON
    
    if request.method == 'POST':#si el metodo de solicitud es POST Agregar datos
        serializer = PlataformaSerializar(data = request.data)#el serializador del Modelo Plataforma a serializar de la data con una soliciudo de Agregar de la data agregara datos al diccionario JSON
        if serializer.is_valid(): #si el serializador es valido 
            serializer.save()#el serializador lo guarda
            return Response(serializer.data,status=status.HTTP_201_CREATED)#retornando como respuesta con el serializador agregara datos de la data con un estado de comuniciacion HTTP que la solicitud de agregar un recurso se ha creado con exito
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)#retornando como respuesta del serializador los errores con el estado de comunicacion HTTP que la solicitud de crear un recorso no se ha creado con exito
    

@api_view(['GET','PUT','DELETE']) #GET = PEDIR DATOS PUT = MODIFICAR DATOS, DELETE = ELIMINAR DATOS 
def plataforma_detalle(request,pk):
    try: #intentando que la variable del dato plataforma del Modelo plataforma pida id  pk de cada dato de la data  
        plataforma = Plataforma.objects.get(id=pk) 
    except Plataforma.DoesNotExist:#exepto el modelo Plataforma no ha existido
        return Response(status=status.HTTP_404_NOT_FOUND)#retornara como respuesta un estado de protocolo comunicacion HTTP o web que no se ha encontrado la pagina 
    
    if request.method == 'GET': #si el metodo de solicitud es GET osea pedir datos
        serializer = PlataformaSerializar(plataforma)#el serializador del Modelo Plataforma ha serializar carga  el dato de la variable de cada plataforma
        return Response(serializer.data)#retornando como respuesta el serializador de la data con el dato serializado como Diccionario Json
    if request.method == 'PUT':#si el metodo de solicitud es PUT osea modificar datos de la base de datos y del diccionario JSON en la api y sistema
        serializer = PlataformaSerializar(plataforma,data=request.data)#el serializador del Modelo Plataforma a serializar carga el dato de la data plataforma con una solicitud PUT de la data para modificar el Dato
        if serializer.is_valid(): # si el serializador es valido 
            serializer.save() #el serializador lo guarda
            return Response(serializer.data) #retornando como respuesta la data del serializador Modificado
        return Response(serializer.errors,status=status.HTTP_404_NOT_FOUND) #retornando como respuesta si es que encuentra errores un estado del protocolo de comunicacion web que la pagina no se ha encontrado
    
    if request.method == 'DELETE': #si el metodo es DELETE osea eliminar 
        plataforma.delete()#el dato de la variable plataforma se elimina
        return Response(status=status.HTTP_204_NO_CONTENT)#retornando como respuesta un estado del protocolo de comunicacion web que no se ha encontrado contenido de ese dato porque ya esta eliminado






def categoriaApi(request):
    categorias = Categoria.objects.all() #la varuiable categorias del Modelo Categoria trae todos los datos de la data ingresados
    data = {
        'categorias':list(#la data categorias que es el listado que carga los valores da la data categorias ingresados en el sistema y base de datos
            categorias.values('nombre_categoria')

        )
    }
    return JsonResponse(data) #retornando como respuesta la data con los datos ingresados como Diccionario Json


@api_view(['GET','POST'])#GET = Pedir datos  , POST = agregar datos
def categoria_listado(request):
    if request.method == 'GET':#si la solicitud es con el metodo GET osea pedir datos
        categorias = Categoria.objects.all()#de la variable categorias del modelo Categoria traera todos los datos ingresados 
        serializer = CategoriaSerializar(categorias,many=True)#el serializador del Modelo Categoria a serializar con la data categorias pedira todos los datos ingresados en el sistema
        return Response(serializer.data)#retornando como respuesta los datos de la data serializados como diccionario Json
    
    if request.method == 'POST': #si el metodo de solicitud es Post osea agregar Datos 
        serializer = CategoriaSerializar(data = request.data)#el serializador del Modelo Categoria a serializar de la data que es igual a la solicitud  de agregar Datos de la data del dato ingresado al Diccionario Json y sistema
        if serializer.is_valid():#si el serializador es valido
            serializer.save()#el serializador lo guarda el dato creado
            return Response(serializer.data,status=status.HTTP_201_CREATED)#retornando como respuesta la data serializada  de los datos agregados con un estado de protocolo de comunicacion web que se ha creado con exito el recurso
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)#retornando como respuesta los errores si es que los hay del serializador con un estado de comunicacion que no se ha creado la solicitud a agregar datos con exito
    

@api_view(['GET','PUT','DELETE']) #GET = PEDIR DATOS, PUT = MODIFICAR DATOS,DELETE = ELIMINAR DATOS
def categoria_detalle(request,pk):
    try:#intentando que el dato categoria del Modelo categoria pida los datos con el id que es pk
        categoria = Categoria.objects.get(id=pk)
    except Categoria.DoesNotExist: #exepto que el modelo Categoria no ha existido
        return Response(status=status.HTTP_404_NOT_FOUND) #retorna una respuesta con un estado de protocolo de comunicacion web que la pagina web no se ha encontrado
    
    if request.method == 'GET': #si la solicitud del metodo  es GET osea pedir datos 
        serializer = CategoriaSerializar(categoria)#el serializador del modelo Categoria a serializar pide el dato de la  categoria
        return Response(serializer.data)#retornando como respuesta la data del serializador serializada
    if request.method == 'PUT':#si el metodo de solicitud es PUT osea modificar los datos 
        serializer = CategoriaSerializar(categoria,data=request.data)#el serializador Categoria ha serializar carga el dato de cada categoria con la solicitud de modificar de la data
        if serializer.is_valid():#si el serializar es valido 
            serializer.save()#el serializador lo guarda el dato modificado
            return Response(serializer.data)#retornando como respuesta la data serializada y modificada
        return Response(serializer.errors,status=status.HTTP_404_NOT_FOUND)#retornando si es que el serializador presenta errores un estado de comunicacion de protocolo web que la pagina web no se ha encontrado
    
    if request.method == 'DELETE': #si el metodo de solicitud es Delete osea eliminar
        categoria.delete()#el dato osea la categoria se elimina
        return Response(status=status.HTTP_204_NO_CONTENT)#retornando como respuesta el estado de comunicacion web que no ha encontrado el dato osea el dato ya no esta y no hay contenido de el
    





def comentarioApi(request):
    comentarios = Comentario.objects.all() #la varuiable comentarios del Modelo Comentario trae todos los datos de la data ingresados
    data = {
        'comentarios':list(#la data comentarios que es el listado que carga los valores da la data comentarios ingresados en el sistema y base de datos
            comentarios.values('usuario','texto','fecha')

        )
    }
    return JsonResponse(data)#retornando como respuesta la data con los datos ingresados como Diccionario Json


@api_view(['GET','POST'])#GET = Pedir datos  , POST = agregar datos
def comentario_listado(request):
    if request.method == 'GET':#si la solicitud es con el metodo GET osea pedir datos
        comentarios = Comentario.objects.all()#de la variable comentarios del modelo Comentario traera todos los datos ingresados 
        serializer = ComentarioSerializar(comentarios,many=True)#el serializador del Modelo Comentario ha serializar de la data comentarios pide todos los datos ingresados del sistema
        return Response(serializer.data)#retornando como respuesta los datos de la data serializados como diccionario Json
    
    if request.method == 'POST':#si el metodo de solicitud es Post osea agregar Datos 
        serializer = ComentarioSerializar(data = request.data)#el serializador del Modelo Comentario a serializar de la data que es igual a la solicitud  de agregar Datos de la data del dato ingresado al Diccionario Json y sistema
        if serializer.is_valid():#si el serializador es valido
            serializer.save()#el serializador lo guarda el dato creado
            return Response(serializer.data,status=status.HTTP_201_CREATED)#retornando como respuesta la data serializada  de los datos agregados con un estado de protocolo de comunicacion web que se ha creado con exito el recurso
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)#retornando como respuesta los errores si es que los hay del serializador con un estado de comunicacion que no se ha creado la solicitud a agregar datos con exito
    

@api_view(['GET','PUT','DELETE'])#GET = PEDIR DATOS, PUT = MODIFICAR DATOS,DELETE = ELIMINAR DATOS
def comentario_detalle(request,pk):
    try:#intentando que el dato comentario del Modelo comentario pida los datos con el id que es pk
        comentario = Comentario.objects.get(id=pk)
    except Comentario.DoesNotExist: #exepto que el modelo Comentario no ha existido
        return Response(status=status.HTTP_404_NOT_FOUND)#retorna una respuesta con un estado de protocolo de comunicacion web que la pagina web no se ha encontrado
    
    if request.method == 'GET':#si la solicitud del metodo  es GET osea pedir datos 
        serializer = ComentarioSerializar(comentario)#el serializador del modelo Comentario a serializar pide el dato de la  comentario
        return Response(serializer.data)#retornando como respuesta la data del serializador serializada
    if request.method == 'PUT':#si el metodo de solicitud es PUT osea modificar los datos 
        serializer = ComentarioSerializar(comentario,data=request.data)#el serializador Comentario ha serializar carga el dato de cada comentario con la solicitud de modificar de la data
        if serializer.is_valid():#si el serializar es valido 
            serializer.save()#el serializador lo guarda el dato modificado
            return Response(serializer.data)#retornando como respuesta la data serializada y modificada
        return Response(serializer.errors,status=status.HTTP_404_NOT_FOUND)#retornando si es que el serializador presenta errores un estado de comunicacion de protocolo web que la pagina web no se ha encontrado
    
    if request.method == 'DELETE':#si el metodo de solicitud es Delete osea eliminar
        comentario.delete()#el dato osea la categoria se elimina
        return Response(status=status.HTTP_204_NO_CONTENT)#retornando como respuesta el estado de comunicacion web que no ha encontrado el dato osea el dato ya no esta y no hay contenido de el
    
    






def movimientosApi(request):
    movimientos = Movimientos.objects.all()#la variable movimientos del modelo Movimientos traera todos los datos ingresados en el sistema y en la bd de la data
    data = {
        'movimientos':list(#de la data movimientos que es un listado cargara todos los valores ingresados  de la data movimientos
            movimientos.values('videojuego','cantidad','tipo','fecha')

        )
    }
    return JsonResponse(data)#retornando como respuesta la data ingresada comom Diccionario Json 


@api_view(['GET','POST'])#GET = Pedir datos  , POST = agregar datos
def movimientos_listado(request):
    if request.method == 'GET':#si la solicitud es con el metodo GET osea pedir datos
        movimientos = Movimientos.objects.all()#de la variable movimientos del modelo Movimientos traera todos los datos ingresados 
        serializer = MovimientosSerializar(movimientos,many=True)#el serializador del Modelo Movimientos ha serializar de la data movimientos pide todos los datos ingresados del sistema
        return Response(serializer.data)#retornando como respuesta los datos de la data serializados como diccionario Json
    
    if request.method == 'POST':#si el metodo de solicitud es Post osea agregar Datos 
        serializer = MovimientosSerializar(data = request.data)#el serializador del Modelo Movimientos a serializar de la data que es igual a la solicitud  de agregar Datos de la data del dato ingresado al Diccionario Json y sistema
        if serializer.is_valid():#si el serializador es valido
            serializer.save()#el serializador lo guarda el dato creado
            return Response(serializer.data,status=status.HTTP_201_CREATED)#retornando como respuesta la data serializada  de los datos agregados con un estado de protocolo de comunicacion web que se ha creado con exito el recurso
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)#retornando como respuesta los errores si es que los hay del serializador con un estado de comunicacion que no se ha creado la solicitud a agregar datos con exito
    

@api_view(['GET','PUT','DELETE'])#GET = PEDIR DATOS, PUT = MODIFICAR DATOS,DELETE = ELIMINAR DATOS
def movimientos_detalle(request,pk):
    try:#intentando que el dato movimiento del Modelo Movimiento pida los datos con el id que es pk
        movimiento = Movimientos.objects.get(id=pk)
    except Movimientos.DoesNotExist:#exepto que el modelo Movimiento no ha existido
        return Response(status=status.HTTP_404_NOT_FOUND)#retorna una respuesta con un estado de protocolo de comunicacion web que la pagina web no se ha encontrado
    
    if request.method == 'GET':#si la solicitud del metodo  es GET osea pedir datos 
        serializer = MovimientosSerializar(movimiento)#el serializador del modelo Movimientos a serializar pide el dato de la  movimiento
        return Response(serializer.data)#retornando como respuesta la data del serializador serializada
    if request.method == 'PUT':#si el metodo de solicitud es PUT osea modificar los datos 
        serializer = MovimientosSerializar(movimiento,data=request.data)#el serializador Movimiento ha serializar carga el dato de cada movimiento con la solicitud de modificar de la data
        if serializer.is_valid():#si el serializar es valido 
            serializer.save()#el serializador lo guarda el dato modificado
            return Response(serializer.data)#el serializador lo guarda el dato modificado
        return Response(serializer.errors,status=status.HTTP_404_NOT_FOUND)#retornando como respuesta la data serializada y modificada
    
    if request.method == 'DELETE':#si el metodo de solicitud es Delete osea eliminar
        movimiento.delete()#el dato osea el movimiento se elimina
        return Response(status=status.HTTP_204_NO_CONTENT)#retornando como respuesta el estado de comunicacion web que no ha encontrado el dato osea el dato ya no esta y no hay contenido de el
    

