from django.db import models
from pacientes.models import Paciente
import uuid

class Consulta(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE, related_name="consultas")
    fecha = models.DateTimeField(auto_now_add=True)
    motivo = models.TextField()
    diagnostico = models.TextField(blank=True, null=True)
    tratamiento = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Consulta {self.id} - {self.paciente}"


class ImagenDermatologica(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    consulta = models.ForeignKey(Consulta, on_delete=models.CASCADE, related_name="imagenes")
    imagen = models.ImageField(upload_to="dermatologia/")
    descripcion = models.CharField(max_length=255, blank=True, null=True)
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Imagen de {self.consulta.id}"
