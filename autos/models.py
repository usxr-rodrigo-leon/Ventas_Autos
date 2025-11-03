from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class Auto(models.Model):
    marca = models.CharField(max_length=100)
    modelo = models.CharField(max_length=100)
    descripcion = models.TextField()
    fecha_publicacion = models.DateTimeField(auto_now_add=True)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name='autos')
    imagen = models.ImageField(upload_to='autos/', blank=True, null=True)

    class Meta:
        ordering = ['-fecha_publicacion']

    def __str__(self):
        return f"{self.marca} {self.modelo}"


class Mensaje(models.Model):
    nombre = models.CharField(max_length=120)
    correo = models.EmailField()  # ← ✅ renombrado aquí
    contenido = models.TextField()
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-creado_en']

    def __str__(self):
        return f"Mensaje de {self.nombre}"
