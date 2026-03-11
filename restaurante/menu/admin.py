from django.contrib import admin
from .models import Categoria, Alergeno, Ingrediente, Plato

# Register your models here.

class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nombre']

    def get_queryset(self, request):
        return super().get_queryset(request).using('supabase_ro')

admin.site.register(Categoria, CategoriaAdmin)


class AlergenoAdmin(admin.ModelAdmin):
    list_display = ['nombre']

    def get_queryset(self, request):
        return super().get_queryset(request).using('supabase_ro')

admin.site.register(Alergeno, AlergenoAdmin)


class IngredienteAdmin(admin.ModelAdmin):
    list_display = ['nombre']

    def get_queryset(self, request):
        return super().get_queryset(request).using('supabase_ro')

admin.site.register(Ingrediente, IngredienteAdmin)


class PlatoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'precio', 'categoria', 'disponible']
    list_filter = ['categoria', 'disponible']
    search_fields = ['nombre', 'descripcion']

    def get_queryset(self, request):
        return super().get_queryset(request).using('supabase_ro')

admin.site.register(Plato, PlatoAdmin)
