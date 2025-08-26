from django import forms
from .models import Flight

class FlightForm(forms.ModelForm):
    class Meta:
        model = Flight
        fields = ['nombre', 'tipo', 'precio']
        widgets = {
            'tipo': forms.Select(choices=Flight.TIPO_CHOICES),  # HTML <select>
        }

    def clean_nombre(self):
        nombre = self.cleaned_data['nombre'].strip()
        if not nombre:
            raise forms.ValidationError('El nombre no puede estar vacío.')
        return nombre

    def clean_precio(self):
        precio = self.cleaned_data['precio']
        if precio is None or precio < 0:
            raise forms.ValidationError('El precio debe ser un número positivo.')
        return precio