from django.db import models
from .plato import Plato
from .ingrediente import Ingrediente

class PlatoIngrediente(models.Model):
    plato = models.ForeignKey(Plato, on_delete=models.CASCADE, related_name='ingredientes_base')
    ingrediente = models.ForeignKey(Ingrediente, on_delete=models.CASCADE)
    cantidad = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.cantidad} {self.ingrediente.unidad_medida} de {self.ingrediente.nombre} en {self.plato.nombre}"
