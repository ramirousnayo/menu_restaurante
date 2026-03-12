from django.db import models

class Mozo(models.Model):
    nombre = models.CharField(max_length=100)
    turno = models.CharField(max_length=50) # Mañana, Tarde, Noche
    zona_atencion = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre
