from django.db import models

from django.db import models
from django.core.validators import MinValueValidator

class Flight(models.Model):
    TIPO_CHOICES = [
        ('Nacional', 'Nacional'),
        ('Internacional', 'Internacional'),
    ]

    # id autoincremental viene por defecto como primary key si no defines otro
    nombre = models.CharField(max_length=120)
    tipo = models.CharField(max_length=13, choices=TIPO_CHOICES)
    precio = models.FloatField()

    class Meta:
        ordering = ['precio']  # listar por precio ascendente

    def __str__(self):
        return f'{self.nombre} ({self.tipo}) - ${self.precio}'