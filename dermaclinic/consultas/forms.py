from django import forms
from .models import Consulta, ImagenDermatologica

class ConsultaForm(forms.ModelForm):
    class Meta:
        model = Consulta
        fields = ["motivo", "diagnostico", "tratamiento"]
        widgets = {
            "motivo": forms.Textarea(attrs={"rows":3}),
            "diagnostico": forms.Textarea(attrs={"rows":3}),
            "tratamiento": forms.Textarea(attrs={"rows":3}),
        }

class ImagenForm(forms.ModelForm):
    class Meta:
        model = ImagenDermatologica
        fields = ["imagen", "descripcion"]
