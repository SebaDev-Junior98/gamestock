# 🎮 GameStock

GameStock es un sistema web de gestión de videojuegos desarrollado con Python y Django, enfocado en la administración de videojuegos mediante distintos roles de usuario, autenticación segura y control de permisos.

---

# 📌 Características principales

- Sistema de autenticación con Django Authentication (`django.contrib.auth`)
- Registro de usuarios
- Inicio de sesión
- Recuperación de contraseña mediante Gmail SMTP
- Control de acceso basado en roles
- CRUD de mantenedores
- Dashboard administrativo
- Búsqueda dinámica en tiempo real
- Carrito de compras simulado
- Gestión de comentarios
- Protección de rutas mediante autenticación y permisos

---

# 👥 Roles del sistema

## Cliente

Los usuarios con perfil cliente pueden:

- Visualizar videojuegos
- Buscar videojuegos en tiempo real
- Agregar videojuegos al carrito simulado
- Crear comentarios
- Editar comentarios propios
- Eliminar comentarios propios
- Visualizar mantenedores en modo lectura

## Vendedor

Los usuarios con perfil vendedor pueden administrar:

- Videojuegos
- Categorías
- Plataformas
- Movimientos

El vendedor puede:

- Agregar registros
- Modificar registros
- Eliminar registros
- Listar información

---

# 🔒 Control de permisos

El sistema implementa control de acceso basado en roles.

Si un usuario cliente intenta acceder a funcionalidades restringidas para vendedores, el sistema responde con un error:

```bash
403 Forbidden


# 🛠️ Tecnologías utilizadas

## Backend
- Python
- Django

## Frontend
- HTML5
- CSS3
- JavaScript
- Bootstrap

## Base de datos
- SQLite

## Herramientas y control de versiones
- Git
- GitHub

## Servicios y Cloud
- Gmail SMTP
- Google Drive
- AWS (aprendizaje y práctica)

```bash
403 Forbidden
