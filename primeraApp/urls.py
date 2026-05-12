from django.contrib import admin
from django.urls import path,include
from django.contrib.auth import views as auth_views
from primeraApp import views as vista
from django.conf import settings
from django.conf.urls.static import static
from gamestockApi import views as vistaApi

urlpatterns = [
    path('', vista.inicio,name="inicio"),
    path('agregar_videojuego/',vista.agregar_videojuego,name="agregar_videojuego"),
    path('agregar_categoria/',vista.agregar_categoria,name="agregar_categoria"),
    path('agregar_plataforma/',vista.agregar_plataforma,name="agregar_plataforma"),
    path('agregar_movimientos/',vista.agregar_movimientos,name="agregar_movimientos"),
    path('listar_categoria/',vista.listar_categoria,name="listar_categoria"),
    path('listar_plataforma/',vista.listar_plataforma,name="listar_plataforma"),
    path('listar_videojuego/',vista.listar_videojuego,name="listar_videojuego"),
    path('listar_movimientos/',vista.listar_movimientos,name="listar_movimientos"),
    path('videojuegoEdit/<int:videojuego_id>/',vista.cargar_editar_videojuego,name="editarVideojuego"),
    path('videojuegoEditado/<int:videojuego_id>/',vista.editar_videojuego,name="videojuegoEditado"),
    path('plataformaEdit/<int:plataforma_id>/',vista.cargar_editar_plataforma,name="editarPlataforma"),
    path('plataformaEditado/<int:plataforma_id>/',vista.editar_plataforma,name="plataformaEditado"),
    path('movimientosEdit/<int:movimientos_id>/',vista.cargar_editar_movimientos,name="editarMovimientos"),
    path('movimientosEditado/<int:movimientos_id>/',vista.editar_movimientos,name="movimientosEditado"),
    path('categoriaEdit/<int:categoria_id>/',vista.cargar_editar_categoria,name="editarCategoria"),
     path('categoriaEditado/<int:categoria_id>/',vista.editar_categoria,name="categoriaEditado"),
    path('inicio/',vista.inicio,name="inicio"),
   path('accounts/',include('django.contrib.auth.urls')),
    path('registrarse/',vista.registrarse,name="registrarse"),
    path('quienessomos/',vista.quienessomos,name="quienessomos"),
    path('eliminarCategoria/<int:categoria_id>/',vista.eliminar_categoria,name="eliminarCategoria"),
    path('eliminarPlataforma/<int:plataforma_id>/',vista.eliminar_plataforma,name="eliminarPlataforma"),
    path('eliminarMovimientos/<int:movimientos_id>/',vista.eliminar_movimientos,name="eliminarMovimientos"),
    path('ver_carrito/',vista.ver_carrito,name="ver_carrito"),
    path('agregar_carrito/<int:videojuego_id>/',vista.agregar_carrito,name="agregar_carrito"),
    path('eliminarVideojuego/<int:videojuego_id>/',vista.eliminar_videojuego,name="eliminarVideojuego"),
    path('recuperar-password/',auth_views.PasswordResetView.as_view(template_name='registration/recuperar_password.html'),name='password_reset'),
    path('recuperar-password/enviado/',auth_views.PasswordResetDoneView.as_view(template_name='registration/password_reset_done.html'),name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='registration/password_reset_confirm.html'),name='password_reset_confirm'),
    path('reset/completado/',auth_views.PasswordResetCompleteView.as_view(template_name='registration/password_reset_complete.html'),name='password_reset_complete'),
    path('buscar-videojuegos/', vista.buscar_videojuegos, name='buscar_videojuegos'),
    path('eliminarComentario/<int:comentario_id>/',vista.eliminar_comentario,name="eliminarComentario"),
    path('comentarioEdit/<int:comentario_id>/',vista.editar_comentario,name="editarComentario"),
    #Rutas de la Api Rest ful de Gamestock
    path('videojuegosApi/',vistaApi.videojuegosApi,name="videojuegosApi"),
    path('videojuegosListApi/',vistaApi.videojuegos_listado,name="videojuegosListApi"),
    path('videojuegosListApi/<int:pk>/',vistaApi.videojuegos_detalle,name="videojuegosDetalleApi"),
    path('plataformaApi/',vistaApi.plataformaApi,name="plataformaApi"),
    path('plataformaListApi/',vistaApi.plataforma_listado,name="plataformaListApi"),
    path('plataformaListApi/<int:pk>/',vistaApi.plataforma_detalle,name="plataformaDetalleApi"),
    path('categoriaApi/',vistaApi.categoriaApi,name="categoriaApi"),
    path('categoriaListApi/',vistaApi.categoria_listado,name="categoriaListApi"),
    path('categoriaListApi/<int:pk>/',vistaApi.categoria_detalle,name="categoriaDetalleApi"),
    path('comentarioApi/',vistaApi.comentarioApi,name="comentarioApi"),
    path('comentarioListApi/',vistaApi.comentario_listado,name="comentarioListApi"),
    path('comentarioListApi/<int:pk>/',vistaApi.comentario_detalle,name="comentarioDetalleApi"),
    path('movimientosApi/',vistaApi.movimientosApi,name="movimientosApi"),
    path('movimientosListApi/',vistaApi.movimientos_listado,name="movimientosListApi"),
    path('movimientosListApi/<int:pk>/',vistaApi.movimientos_detalle,name="movimientosDetalleApi"),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)