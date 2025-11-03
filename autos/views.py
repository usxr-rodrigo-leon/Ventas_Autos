from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from .models import Auto, Categoria
from .forms import AutoForm, CategoriaForm, MensajeForm


# 🏠 Página principal
def inicio(request):
    autos = Auto.objects.all()[:12]
    return render(request, 'autos/inicio.html', {'autos': autos})


# 🚗 Lista y filtrado de autos
def lista_autos(request):
    categoria_id = request.GET.get('categoria')
    categorias = Categoria.objects.all()
    autos = Auto.objects.all()

    if categoria_id:
        autos = autos.filter(categoria_id=categoria_id)

    context = {
        'autos': autos,
        'categorias': categorias,
        'categoria_sel': categoria_id
    }
    return render(request, 'autos/lista_autos.html', context)


# ➕ Agregar nuevo auto
def agregar_auto(request):
    if request.method == 'POST':
        form = AutoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Auto agregado correctamente.')
            return redirect('lista_autos')
        else:
            messages.error(request, 'Ocurrió un error al guardar el auto.')
    else:
        form = AutoForm()
    return render(request, 'autos/agregar_auto.html', {'form': form})


# 🏷️ Agregar nueva categoría
def agregar_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoría creada correctamente.')
            # 🔁 Redirige a la lista de categorías
            return redirect('lista_categorias')
        else:
            messages.error(request, 'Ocurrió un error al guardar la categoría.')
    else:
        form = CategoriaForm()
    return render(request, 'autos/agregar_categoria.html', {'form': form})


# 📋 Listar categorías
def lista_categorias(request):
    categorias = Categoria.objects.all()
    return render(request, 'autos/lista_categorias.html', {'categorias': categorias})


# ✏️ Editar categoría
def editar_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoría actualizada correctamente.')
            return redirect('lista_categorias')
        else:
            messages.error(request, 'Ocurrió un error al actualizar la categoría.')
    else:
        form = CategoriaForm(instance=categoria)

    return render(request, 'autos/agregar_categoria.html', {
        'form': form,
        'editando': True,
        'categoria': categoria
    })


# 🗑️ Eliminar categoría
def eliminar_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    if request.method == 'POST':
        categoria.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False}, status=400)


# ℹ️ Página "Acerca de mí"
def about(request):
    return render(request, 'autos/about.html')


# 💬 Enviar mensaje
def mensajes(request):
    if request.method == 'POST':
        form = MensajeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Gracias por tu mensaje. ¡Te contactaremos pronto!')
            return redirect('mensajes')
        else:
            messages.error(request, 'Verifica los datos antes de enviar el mensaje.')
    else:
        form = MensajeForm()

    return render(request, 'autos/mensajes.html', {'form': form})


# 🔍 Ver detalle de un auto (vista del inicio, sin botones)
def detalle_auto_inicio(request, auto_id):
    auto = get_object_or_404(Auto, id=auto_id)
    return render(request, 'autos/detalle_auto_inicio.html', {'auto': auto})


# 🔍 Ver detalle de un auto (vista completa con botones)
def detalle_auto(request, auto_id):
    auto = get_object_or_404(Auto, id=auto_id)
    return render(request, 'autos/detalle_auto.html', {'auto': auto})


# ✏️ Editar auto existente
def editar_auto(request, auto_id):
    auto = get_object_or_404(Auto, id=auto_id)
    if request.method == 'POST':
        form = AutoForm(request.POST, request.FILES, instance=auto)
        if form.is_valid():
            form.save()
            messages.success(request, 'Auto actualizado correctamente.')
            return redirect('detalle_auto', auto_id=auto.id)
        else:
            messages.error(request, 'Ocurrió un error al actualizar el auto.')
    else:
        form = AutoForm(instance=auto)
    return render(request, 'autos/editar_auto.html', {'form': form, 'auto': auto})


# 🗑️ Eliminar auto
def eliminar_auto(request, auto_id):
    auto = get_object_or_404(Auto, id=auto_id)
    if request.method == 'POST':
        auto.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False}, status=400)
