from django.db import models

# Create your models here.
class Empleado(models.Model):
    nombre = models.CharField(max_length=45)
    apellido = models.CharField(max_length=45)
    telefono = models.CharField(max_length=15)
    email = models.CharField(max_length=100)
    puesto = models.CharField(max_length=50)

    def __str__(self):
        return f"Empleado {self.nombre} - {self.apellido} (Puesto: {self.puesto})"