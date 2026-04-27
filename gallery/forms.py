from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import UserImage

class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True, help_text="Requerido. Ingrese una dirección de correo válida.")

    class Meta:
        model = User
        fields = ("username", "email")

class ImageUploadForm(forms.ModelForm):
    class Meta:
        model = UserImage
        fields = ['image']
        widgets = {
            'image': forms.FileInput(attrs={'class': 'form-control file-input', 'accept': 'image/*'})
        }
