from django.db import models
from .plato import Plato

class Resena(models.Model):
    calificacion = models.PositiveSmallIntegerField() # 1 a 5
    comentario = models.TextField(blank=True, null=True)
    plato = models.ForeignKey(Plato, on_delete=models.CASCADE, related_name='resenas')

    def __str__(self):
        return f"Reseña {self.calificacion}/5 para {self.plato.nombre}"
