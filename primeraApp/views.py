from django.shortcuts import render,redirect,get_object_or_404
from primeraApp.forms import CalificacionForm,ComentarioForm,PlataformaForm,VideojuegoForm,MovimientosForm,CategoriaForm,RegistroForm
from django.db.models import Avg
from primeraApp.models import Calificacion,Comentario,Plataforma,Videojuego,Categoria,Movimientos
from django.db.models import Q
from django.core.exceptions import PermissionDenied
from django.contrib.auth.decorators import permission_required
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
@login_required
def inicio(request):
    total_categorias = Categoria.objects.count()   #la variable total categorias del Modelo Categoria cuenta todos los datos ingresados
    total_plataformas = Plataforma.objects.count()  #la variable total plataformas del Modelo Plataforma cuenta todos los datos ingresados
    total_movimientos = Movimientos.objects.count() #la variable total movimientos del Modelo Movimientos cuenta todos los datos ingresadoss
    total_videojuegos = Videojuego.objects.count() # la variable total videojuegos del Modelo Videojuego cuenta todos los datos ingresados

    # 🔹 formularios
    form_calificacion = CalificacionForm() #la variable form calificacion es del Formulario Calificacion
    form_comentario = ComentarioForm() #la variable form comentario es del Formulario Comentario

    # 🔹 guardar calificación
    if request.method == "POST": #si el metodo de solicitud es Post de envio de datos
        if "calificacion_submit" in request.POST: #si calificacion submit esta en una solicitud de envio de datos POST
            form_calificacion = CalificacionForm(request.POST) #la variabble form calificacion del Formulario Calificacion se realiza con una solicitud de envio de datos POST
            if form_calificacion.is_valid():#si la variable form calificacion que hace referencia al formulario Calificacion esta valido
                calificacion = form_calificacion.save(commit=False) #la variable calificacion  es igual al formulario Calificacion con su variable form calificacion lo guarda pero sin cambios con un commit
                calificacion.usuario = request.user #la calificacion  debe ser de una solicitud de un usuario de Auth_user
                calificacion.save()#la calificacion se guarda
                return redirect('inicio')#retornando y redirigiendo al template de inicio donde se encuentra el panel dashboard

        if "comentario_submit" in request.POST: #si el comentario se sube en una solicitud de envio de datos POST
            form_comentario = ComentarioForm(request.POST)#la variable form comentario que hace referencia al Comentario Form se realiza con una solicitud de envio de datos POST
            if form_comentario.is_valid():#si el form comentario variable del formulario ComentarioForm  esta valido
                comentario = form_comentario.save(commit=False) #la variable comentario del formulario comentario se guarda pero sin cambios 
                comentario.usuario = request.user #el comentario debe realizarlo con una solicitud de un usuario de la tabla Auth_user 
                comentario.save() #el comentario se guarda
                return redirect('inicio') #retornando y redirigiendo al template de inicio

    # 🔹 promedio
    promedio = Calificacion.objects.aggregate(Avg('puntuacion'))['puntuacion__avg'] or 0 # la variable promedio es igual al Modelo Calificacion agregando los datos del Promedio  de la variable puntuacion  o dejandola como 0

    # 🔹 comentarios
    comentarios = Comentario.objects.all().order_by('-id') #la variable comentarios del Modelo Comentario trae todos los datos ordenado por el campo de su -id para ocultarlo


    #data 
    contexto = {    
        'videojuegos': total_videojuegos, #videojuegos es a la variable total  videojuegos
        'categorias': total_categorias, #categorias  es a la variable total categorias
        'plataformas': total_plataformas,#plataformas es a la variable total plataformas
        'movimientos': total_movimientos,#movimientos es a la variable total movimientos
        'form_calificacion': form_calificacion, #form calificacion es a la variable form calificacion
        'form_comentario': form_comentario, #form comentario es a la variable form comentario
        'promedio': round(promedio, 1), #promedio se redondea en un decimal 
        'comentarios': comentarios #comentarios es a la variable comentarios
    }


    return render(request,"primeraApp/inicio.html",contexto) # retornando y renderizando  y cargando la solicitud con el template inicio con su data contexto


@login_required
def eliminar_comentario(request,comentario_id):
    comentario = get_object_or_404(Comentario,id=comentario_id) #la variable comentario obtiene  o no encuentra una respuesta del Modelo Comentario a travez de su id comentario
    if comentario.usuario == request.user: #si el comentario de un usuario es una solicitud de usuario
        comentario.delete() #se elimina el comentario
    return redirect('inicio') #redirigiendo al template del inicio 

@login_required
def editar_comentario(request,comentario_id):
    total_categorias = Categoria.objects.count()   #la variable total categorias del Modelo Categoria cuenta todos los datos ingresados
    total_plataformas = Plataforma.objects.count()  #la variable total plataformas del Modelo Plataforma cuenta todos los datos ingresados
    total_movimientos = Movimientos.objects.count() #la variable total movimientos del Modelo Movimientos cuenta todos los datos ingresadoss
    total_videojuegos = Videojuego.objects.count() # la variable total videojuegos del Modelo Videojuego cuenta todos los datos ingresados
    form_calificacion = CalificacionForm() #la variable form calificacion es del Formulario Calificacion
    form_comentario = ComentarioForm() #la variable form comentario es del Formulario Comentario

    comentario = get_object_or_404(Comentario,id=comentario_id)  # la variable comentario obtiene o no encuentra del modelo Comentario a travez de su id comentario_id los datos
    if comentario.usuario != request.user: #si el comentario no es igual a una solicitud de usuario 
        return redirect('inicio') #retorna redirigiendo al template de inicio 
    if request.method == 'POST': #si la solicitud esta con el metodo POST y envia los datos
        form = ComentarioForm(request.POST,instance=comentario) #carga el formulario Comentario con la solicitud POST para enviar datos
        if form.is_valid(): #si el formulario esta valido
            form.save() #lo guarda
            return redirect('inicio') #retornando y redirigiendo al template de inicio
    else:
        form = ComentarioForm(instance=comentario) # de lo contrario carga el formulario Comentario con la instancia comentario

     # 🔹 promedio
    promedio = Calificacion.objects.aggregate(Avg('puntuacion'))['puntuacion__avg'] or 0 # la variable promedio es igual al Modelo Calificacion agregando los datos del Promedio  de la variable puntuacion  o dejandola como 0

    # 🔹 comentarios
    comentarios = Comentario.objects.all().order_by('-id') #la variable comentarios del Modelo Comentario trae todos los datos ordenado por el campo de su -id para ocultarlo
    return render(request, 'primeraApp/inicio.html', {
    'videojuegos': total_videojuegos,
    'categorias': total_categorias,
    'plataformas': total_plataformas,
    'movimientos': total_movimientos,
    'form_calificacion': form_calificacion,
    'form_comentario': form_comentario,
    'promedio': round(promedio, 1),
    "comentarios": comentarios,  
    "form": form,
    "comentario_editando": comentario,
})
#retornando y renderizando la solicitud  con la data del total de mantenedores de datos ingresados con la calificacion redondeada en un decimal con los comentarios y el formulario de edicion de comentario


    

    



@permission_required('primeraApp.add_videojuego',raise_exception=True)
@login_required
def  agregar_videojuego(request):
    if request.method == 'POST': # si la solicitud esta con el metodos POST 
        form = VideojuegoForm(request.POST,request.FILES) #carga el formulario Videojuego con la solicitud POST para enviar los datos
        if form.is_valid(): # Si el formulario es valido
            form.save() # lo guarda
            return redirect("listar_videojuego") #redirigiendo al listado videojuego
    else:
        form = VideojuegoForm() #de lo contrario carga el formulario Videojuego denuevo con los mismos valores
    return render(request,"primeraApp/agregar_videojuego.html",{ "abrir_modal":True,"form":form}) # retornando y renderizando la solicitud con  el template de Agregar videojuego




@login_required
def cargar_editar_videojuego(request,videojuego_id): 
    videojuego = get_object_or_404(Videojuego,id=videojuego_id) #la variabel videojeugo obtiene o no el modelo Videojuego con la id videojuego
    form = VideojuegoForm(instance=videojuego) #carga el formulario Videojuego con la instancia videojuego

    return render(request,"primeraApp/videojuegoEdit.html",{"form":form,"videojuego":videojuego,"abrir_modal":True}) #renderizando el template videojuego Edit con el modal o ayax

@login_required
def editar_videojuego(request,videojuego_id):
    videojuego = get_object_or_404(Videojuego,id=videojuego_id) #la variable videojuego obtiene o no se obtiene del modelo Videojuego con su id
    if request.method == 'POST':   #si el metodo de solicitud es POST
        form = VideojuegoForm(request.POST,request.FILES,instance=videojuego,) #del formulario videojuego trae con la solicitud POST para enviar datos del formulario y la instancia videojuego
        if form.is_valid():    #si el formulario esta valido
            if 'foto' in request.FILES: # si la variable foto esta en una solicitud de manejo de archivos 
                videojuego.foto = request.FILES['foto'] #videojuego es un campo foto es igual  y hay una solicitud de archivos como foto
            form.save() #lo guarda
            return redirect('/listar_videojuego/') # y vuelve  o redirige al template del listado 
    else:
        form = VideojuegoForm(instance=videojuego) #de lo contrario carga el formulario con la instancia videojuego
    return render(request,"primeraApp/videojuegoEdit.html",{"form":form,"videojuego":videojuego}) #retornando y renderizando la solicitud con  el template del listado y cargando el formulario con la data  de videojuego

@login_required
def eliminar_videojuego(request,videojuego_id):
    videojuego = get_object_or_404(Videojuego,id=videojuego_id) #la variable videojuego obtiene o no el Modelo Videojuego con el id videojuego
    if not request.user.has_perm('primeraApp.delete_videojuego'): #si no hay una solicitud de un usuario que tiene los permisos adquiridos de acuerdo al perfil o grupo 
        raise PermissionDenied  #el permiso estara denegado para ese usuario y mandara un forbiden 404

    if request.method == 'POST': #si la solicitud esta con el metodo POST para enviar datos
        videojuego.delete() #se elimina el videojuego
        return redirect("/listar_videojuego/") #redirigiendo el listado de videojuego
    
    return render(request,"primeraApp/videojuegoDel.html",{"videojuego":videojuego}) #renderizando el template de videojuego con el formulario videojuego

@permission_required('primeraApp.add_categoria',raise_exception=True)
@login_required
def agregar_categoria(request):
    if request.method == 'POST': #si la solicitud esta con el metodo POST 
        form = CategoriaForm(request.POST) # carga el formulario Categoria con la solicitud POST para enviar datos
        if form.is_valid(): # si el formulario es valido
            form.save()#lo guarda
            return redirect("listar_categoria")# redirigiendo al listado categoria
    else:
        form = CategoriaForm() #de lo contrario carga el formulario Categoria

    return render(request, "primeraApp/agregar_categoria.html", {
        "abrir_modal": True,
        "form": form
    })#renderizando el template agregar categoria con el formulario y el modal o ayax


@login_required
def cargar_editar_categoria(request,categoria_id):
    categoria = get_object_or_404(Categoria,id=categoria_id) #la variable categoria obtiene o no el Modelo categoria con su id categoria
    form = CategoriaForm(instance=categoria) #carga el formulario Categoria con su instancia categoria

    return render(request,"primeraApp/categoriaEdit.html",{"form":form,"categoria":categoria,"abrir_modal":True}) # retornando y renderizando el template categoria edit

@login_required
def editar_categoria(request,categoria_id):
    categoria = get_object_or_404(Categoria,id=categoria_id) #de la variable categoria se obtiene o no se obtiene del modelo Categoria con su id
    if request.method == 'POST': #si el metodo de solicitud es post
        form = CategoriaForm(request.POST,instance=categoria) #del formulario categoria trae con la solicitud POST para enviar datos y la instancia categoria
        if form.is_valid(): #si el formulario es valido
            form.save() #lo guarda
            return redirect('/listar_categoria/') # retornando y redirigiendo al listado de categoria
    else:
        form = CategoriaForm(instance=categoria)  # de lo contrario carga el formulario de Categoria con su instancia
    return render(request,"primeraApp/categoriaEdit.html",{"form":form}) #renderizando el listado de categoria

@login_required
def eliminar_categoria(request,categoria_id):
    categoria = get_object_or_404(Categoria,id=categoria_id) #la variable categoria obtiene o no el modelo Categoria con el id categoria
    if not request.user.has_perm('primeraApp.delete_categoria'): # si el usuario no tiene los permisos 
        raise PermissionDenied  #permiso denegado y manda una respuesta de forbiden 404 que el usuario no tiene los permisos para usar esa cierta funcionabilidad por restriccion de acuerdo al perfil o grupo

    if request.method == 'POST': #si el metodo esta con la solicitud POST para enviar datos
        categoria.delete() # Se elimina la categoria
        return redirect("/listar_categoria/") # retornando y redirigiendo el listado de categoria
    
    return render(request,"primeraApp/categoriaDel.html",{"categoria":categoria}) # retornando y renderizando el template de eliminar categoria


@permission_required('primeraApp.add_plataforma',raise_exception=True)
@login_required
def agregar_plataforma(request):
    if request.method == 'POST': #si la solicitud esta con el metodo POST
        form = PlataformaForm(request.POST,request.FILES) #carga el formulario Plataforma con la solicitud POST
        if form.is_valid():#si el formulario es valido
            form.save() #lo guarda
            return redirect("listar_plataforma") #redirigiendo al listado plataforma 
    else:
        form = PlataformaForm()#de lo contrario carga el formulario Plataforma


    return render(request,"primeraApp/agregar_plataforma.html",{"abrir_modal":True,"form":form}) #renderizando el template agregar plataforma


@login_required
def cargar_editar_plataforma(request,plataforma_id): 
    plataforma = get_object_or_404(Plataforma,id=plataforma_id) #si la plataforma variable obtiene o no el modelo Plataforma con su id plataforma
    form = PlataformaForm(instance=plataforma) #cargando el formulario Plataforma con la instancia plataforma

    return render(request,"primeraApp/plataformaEdit.html",{"form":form,"plataforma":plataforma,"abrir_modal":True}) #retornando y renderizando el template Platasforma edit

@login_required
def editar_plataforma(request,plataforma_id):
    plataforma = get_object_or_404(Plataforma,id=plataforma_id) #si la variable plataforma obtiene  o no el modelo Plataforma con su id
    if request.method == 'POST': #si la solicitud se hace con el metodo POST 
        form = PlataformaForm(request.POST,request.FILES,instance=plataforma) # carga el formulario Plataforma con la solicitud POST y la instancia plataforma
        if form.is_valid(): #si el formulario es valido
            if 'foto' in request.FILES:
                plataforma.foto = request.FILES['foto']
            form.save() #lo guarda
            return redirect('/listar_plataforma/') # redirigiendo al listado de plataforma
    else:
        form = PlataformaForm(instance=plataforma) #de lo contrario carga el formulario Plataforma con la instancia plataforma
    return render(request,"primeraApp/plataformaEdit.html",{"form":form}) # renderizando el template de listado de plataforma

@login_required
def eliminar_plataforma(request,plataforma_id):
    plataforma = get_object_or_404(Plataforma,id=plataforma_id) #la variable plataforma obtiene o no el modelo Plataforma con su id plataforma
    if not request.user.has_perm('primeraApp.delete_plataforma'):
        raise PermissionDenied  

    if request.method == 'POST': #si la solicitud esta con el metodo POST 
        plataforma.delete() #se elimina la plataforma
        return redirect("/listar_plataforma/") #retornando y redirigiendo el listado de plataforma
    
    return render(request,"primeraApp/plataformaDel.html",{"plataforma":plataforma}) #retornando y renderizando el template de plataforma del 




@permission_required('primeraApp.add_movimientos',raise_exception=True)
@login_required
def agregar_movimientos(request): 
    if request.method == 'POST': #si la solicitud esta con el metodo POST
        form = MovimientosForm(request.POST) # carga el formulario movimientos con la solicitud POST
        if form.is_valid(): #Si el formulario es valido
            form.save() #lo guarda 
            return redirect("/listar_movimientos/") #redirigiendo al listado de movimientos
    else:
        form = MovimientosForm()#de lo contrario carga el formulario Movimientos
    return render(request,"primeraApp/agregar_movimientos.html",{"abrir_modal":True,"form":form})#renderizando el template Agregar Movimientos


@login_required
def cargar_editar_movimientos(request,movimientos_id):
    movimientos = get_object_or_404(Movimientos,id=movimientos_id) #la variable movimientos obtiene o no el modelo Movimientos con su id movimientos
    form = MovimientosForm(instance=movimientos) #cargando el formulario Movimientos con la instancia movimientos

    return render(request,"primeraApp/movimientosEdit.html",{"form":form,"movimientos":movimientos,"abrir_modal":True}) #retornado y renderizando el template de movimiento edit 

@login_required
def editar_movimientos(request, movimientos_id):
    movimientos = get_object_or_404(Movimientos, id=movimientos_id) # la variable obtiene o no el modelo Movimientos con su id
    
    if request.method == 'POST': # si  el metodo de solicitud es POST
        form = MovimientosForm(request.POST, instance=movimientos) #carga el formulario Movimientos con solicitud POST con su instancia movimientos
        
        if form.is_valid(): # si el formulario es valido
            movimiento = form.save(commit=False) #la variable movimiento guarda el formulario  pero no los cambios

            # 🔥 REVERTIR MOVIMIENTO ANTERIOR
            if movimientos.tipo == 'entrada': #si el movimiento con el campo tipo es una entrada
                movimientos.videojuego.stock -= movimientos.cantidad #el movimiento del videojuego con su stock es menor o igual a los movimientos con su cantidad
            elif movimientos.tipo == 'salida': #si  el movimiento con el campo tipo es una salida
                movimientos.videojuego.stock += movimientos.cantidad #el movimiento con el campo videojuego con su stock es mayor o igual  a movimientos con su cantidad

            # 🔥 APLICAR NUEVO MOVIMIENTO
            if movimiento.tipo == 'entrada': #si el movimiento con su tipo es entrada 
                movimiento.videojuego.stock += movimiento.cantidad # el movimiento del videojuego con su stock es mayor o igual al movimiento con su stock

            elif movimiento.tipo == 'salida':#si el movimiento con su tipo es salida
                movimiento.videojuego.stock -= movimiento.cantidad #el movimiento con el videojuego y su stock es menor o igual al movimiento con su cantidad

            movimiento.videojuego.save() #se guarda el movimiento del videojuego
            movimiento.save() #guarda el movimiento
       
            return redirect('/listar_movimientos/') #redirigiendo al listado de movimientos
    
    else:
        form = MovimientosForm(instance=movimientos) #de lo contrario carga el formulario Movimientos con la instancia movimientos que hay sin realizar movimientos
    
    return render(request, "primeraApp/movimientosEdit.html", {"form": form}) #renderizando el template de editar movimientos

@login_required
def agregar_carrito(request, videojuego_id):
    carrito = request.session.get('carrito', {}) #la variable carrito es una solitud de sesiones  y obtiene el carrito vacio

    if str(videojuego_id) in carrito: #si el string videojuego con su id esta en el carrito 
        carrito[str(videojuego_id)] += 1 # el carrito del videojuego con su id es mayor o igual a uno
    else: #de lo contrario el carrito con el string data videojuego con su id es igual a uno
        carrito[str(videojuego_id)] = 1

    request.session['carrito'] = carrito #la solicitud es de sesiones con la variable carrito

    return redirect('ver_carrito')  #retorna y redirige el template de ver carrito

@login_required
def ver_carrito(request):
    carrito = request.session.get('carrito', {}) #el carrito es una solicitud de sesiones y obtiene el carrito con la data vacia 
    videojuegos = [] #carga la data videojuegos  en un listado vacio
    total = 0 #con el total de videojuegos en el carrito 0 

    for key, cantidad in carrito.items(): #recorre la clave con la cantidad en el carrito con sus claves y valores (ITEMS)
        juego = Videojuego.objects.get(id=key) #si el juego variable con el Modelo Videojuego obtiene los datos con su id clave 
        juego.cantidad = cantidad #el juego con el campo cantidad es igual a la variable cantidad
        juego.subtotal = juego.precio * cantidad #el juego variable con su subtotal  es igual a un juego con su precio multiplicado con la cantidad
        total += juego.subtotal #el total del videojuego es mayor o igual al subtotal del videojuego 
        videojuegos.append(juego)#agregando la variable videojuego a la data videojuego (APPEND)

    return render(request, "primeraApp/ver_carrito.html", { #retornando y renderizando el template de ver_carrito cargando la data videojuegos con el total  y el modal o ayax
        "videojuegos": videojuegos,
        "total": total,
        "abrir_modal":True
    })
@login_required
def eliminar_movimientos(request,movimientos_id):
    movimientos = get_object_or_404(Movimientos,id=movimientos_id) #la variable movimientos obtiene o no el modelo Movimientos con la id movimientos
    if not request.user.has_perm('primeraApp.delete_movimientos'): #si el usuario que realizo la solicitud no tiene los permisos 
        raise PermissionDenied   #se deniega los permisos a acceder a esa funcionabilidad y responde con un forbiden 404 que el usuario no tiene los permisos de acuerdo a los permisos de acceder a ciertas funcionabilidades de acuerdo al grupo o perfil

    if request.method == 'POST': #si la solicitud esta con el metodo POST
        movimientos.delete() #se elimina el movimientos
        return redirect("/listar_movimientos/") #retornando y redirigiendo el listado movimientos
    
    return render(request,"primeraApp/movimientosDel.html",{"movimientos":movimientos}) #retornando y renderizando el template movimientos del

@permission_required('primeraApp.view_categoria',raise_exception=True)
@login_required
def listar_categoria(request): 
    categorias = Categoria.objects.all() #de la variable categorias trae todos los datos ingresados del modelo Categoria

    data = {
        "categorias":categorias, # data de categorias
        "abrir_modal":True #modal o ayax
    }
    


    return render(request, "primeraApp/listar_categoria.html",data
    )


@permission_required('primeraApp.view_plataforma',raise_exception=True)
@login_required
def listar_plataforma(request):

    plataformas = Plataforma.objects.all() # de la variable plataformas trae todos los datos ingresados del Modelo Plataforma

    data=   {
        "plataformas":plataformas, # de la data plataformas
        "abrir_modal":True

    }
    return render(request, "primeraApp/listar_plataforma.html", data)
@permission_required('primeraApp.view_videojuego',raise_exception=True)
@login_required
def listar_videojuego(request):
    search_query = request.GET.get('search', '')#envia una consulta de busqueda con la solicitud get para que la obtenga de la variable search

    videojuegos = Videojuego.objects.all() #de la data videojuegos especificamente del model Juegos trae todos

    if search_query: #si la  consulta es una busqueda
        videojuegos = videojuegos.filter( #lo filtra del modelo Videojuego los campos nombre y descripcion y los muestra 
            Q(nombre_videojuego__icontains=search_query) |
            Q(descripcion__icontains=search_query)
        )

    return render(request, "primeraApp/listar_videojuego.html", {  #retornando y renderizando el listado de videojuego cargando el modal y la data videojuegos
        "videojuegos": videojuegos,
        "abrir_modal": True
    })
@permission_required('primeraApp.view_movimientos',raise_exception=True)
@login_required
def listar_movimientos(request):
    movimientos = Movimientos.objects.all() #la variable movimientos del modelo Movimientos trae todos los datos ingresados
    data = { 
        "movimientos":movimientos,  # de la data movimientos
        "abrir_modal":True
    }
    return render(request,"primeraApp/listar_movimientos.html",data) # renderizando el template listado de movimientos


def quienessomos(request,):
    return render(request,"primeraApp/quienessomos.html")


def registrarse(request):
    if request.method == 'POST': #si la solicitud esta con el metodo POST
        form = RegistroForm(request.POST) # carga el formulario Registrarse con la solicitud POST
        if form.is_valid(): #Si el formulario es valido
            form.save() #lo guarda 
            return redirect('login') #redirigiendo al login
    else:
        form = RegistroForm()#de lo contrario carga el formulario Registrarse
    return render(request,"registration/registrarse.html",{"form":form})#renderizando el template Registrarse


def buscar_videojuegos(request):
    search = request.GET.get('search', '') #la variable  buscar es una solitud de pedir los datos y obtenerlos  con la variable busqueda esta vacia
    
    resultados = [] #los resultados del listado de busquedas estan vacios

    if search: #si la busqueda 
        videojuegos = Videojuego.objects.filter( #de la data videojuegos  es el modelo Videojuego filtrando
            Q(nombre_videojuego__icontains=search) | #la consulta de bd  se busca por el nombre del videojuego y
            Q(descripcion__icontains=search) # se busca en la otra consulta de bd por la descripcion
        )[:5]  # limitar resultados en 5

        for v in videojuegos: #recorriendo la variable v en la data videojuegos
            resultados.append({ #agregando en la data   las variables de los resultados con la data id es a v.id como nombre videojuegos es a v.nombre_videojuego
                'id': v.id,
                'nombre_videojuego': v.nombre_videojuego,
            })

    return JsonResponse({'resultados': resultados})#retornando con una respuesta de json la data de resultados es a la variable resultados