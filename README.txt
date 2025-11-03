Proyecto Django: venta_autos
============================

Requisitos:
  - Python 3.10+
  - Django 5.x
  - Pillow

Instalación rápida (Windows PowerShell):
  python -m venv venv
  .\venv\Scripts\Activate.ps1
  pip install django pillow
  python manage.py migrate
  python manage.py createsuperuser
  python manage.py runserver

Funcionalidades:
  - Catálogo de autos con imágenes
  - Creación de categorías
  - Formulario de contacto (Mensajes)
  - Tema rojo/negro y marca de agua: "Rodrigo León"

Rutas principales:
  /           -> Inicio con últimos autos
  /autos/     -> Catálogo + filtro por categoría
  /autos/agregar/ -> Form para nuevo auto (sube imagen)
  /categorias/agregar/ -> Crear categorías
  /mensajes/  -> Enviar mensaje
  /about/     -> Acerca de mí
