from django.db import models
from .mesa import Mesa

class Reserva(models.Model):
    fecha = models.DateField()
    hora = models.TimeField()
    nombre_cliente = models.CharField(max_length=150)
    mesa = models.ForeignKey(Mesa, on_delete=models.CASCADE, related_name='reservas')

    def __str__(self):
        return f"Reserva {self.nombre_cliente} - {self.fecha} {self.hora}"
