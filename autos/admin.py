from django.contrib import admin
from .models import Auto, Categoria, Mensaje

@admin.register(Auto)
class AutoAdmin(admin.ModelAdmin):
    list_display = ('marca', 'modelo', 'categoria', 'fecha_publicacion')
    search_fields = ('marca', 'modelo')
    list_filter = ('categoria',)

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre',)
    search_fields = ('nombre',)

@admin.register(Mensaje)
class MensajeAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'correo', 'contenido', 'creado_en')  # ✅ aquí el cambio
    search_fields = ('nombre', 'correo')
