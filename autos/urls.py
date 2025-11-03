from django.urls import path
from . import views

urlpatterns = [
    # 🏠 Página principal
    path('', views.inicio, name='inicio'),
    
    # 🚗 CRUD de Autos
    path('autos/', views.lista_autos, name='lista_autos'),
    path('autos/agregar/', views.agregar_auto, name='agregar_auto'),
    path('autos/<int:auto_id>/', views.detalle_auto, name='detalle_auto'),
    path('autos/<int:auto_id>/editar/', views.editar_auto, name='editar_auto'),
    path('autos/<int:auto_id>/eliminar/', views.eliminar_auto, name='eliminar_auto'),

    # 👁️ Vista ampliada solo de lectura (para inicio)
    path('autos/<int:auto_id>/ver/', views.detalle_auto_inicio, name='detalle_auto_inicio'),

    # 🏷️ CRUD de Categorías
    path('categorias/', views.lista_categorias, name='lista_categorias'),
    path('categorias/agregar/', views.agregar_categoria, name='agregar_categoria'),
    path('categorias/<int:categoria_id>/editar/', views.editar_categoria, name='editar_categoria'),
    path('categorias/<int:categoria_id>/eliminar/', views.eliminar_categoria, name='eliminar_categoria'),

    # 📄 Otras páginas
    path('about/', views.about, name='about'),
    path('mensajes/', views.mensajes, name='mensajes'),
]
