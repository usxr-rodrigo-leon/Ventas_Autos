from django import forms
from .models import Auto, Categoria, Mensaje

class AutoForm(forms.ModelForm):
    class Meta:
        model = Auto
        fields = ['marca', 'modelo', 'descripcion', 'categoria', 'imagen']
        widgets = {
            'marca': forms.TextInput(attrs={'class': 'form-control bg-dark text-light border-secondary'}),
            'modelo': forms.TextInput(attrs={'class': 'form-control bg-dark text-light border-secondary'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control bg-dark text-light border-secondary', 'rows': 4}),
            'categoria': forms.Select(attrs={'class': 'form-select bg-dark text-light border-secondary'}),
            'imagen': forms.ClearableFileInput(attrs={'class': 'form-control bg-dark text-light border-secondary'}),
        }

class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nombre']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control bg-dark text-light border-secondary'}),
        }

class MensajeForm(forms.ModelForm):
    class Meta:
        model = Mensaje
        fields = ['nombre', 'correo', 'contenido']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control bg-dark text-light border-secondary'}),
            'correo': forms.EmailInput(attrs={'class': 'form-control bg-dark text-light border-secondary'}),
            'contenido': forms.Textarea(attrs={
                'class': 'form-control bg-dark text-light border-secondary',
                'rows': 3
            }),
        }
