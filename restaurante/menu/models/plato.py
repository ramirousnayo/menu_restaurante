from django.db import models
from .categoria import Categoria
from .alergeno import Alergeno

class Plato(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    disponible = models.BooleanField(default=True)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name='platos')
    alergenos = models.ManyToManyField(Alergeno, blank=True, related_name='platos')

    def __str__(self):
        return self.nombre
