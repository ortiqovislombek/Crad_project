from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class CustomUserCreationForm(UserCreationForm):
    password1 = forms.CharField(
        label='Parol',
        widget=forms.PasswordInput(attrs={'placeholder': 'Parol kiriting'})
    )
    password2 = forms.CharField(
        label='Parolni tasdiqlang',
        widget=forms.PasswordInput(attrs={'placeholder': 'Parolni qayta kiriting'})
    )

    class Meta:
        model = User
        fields = ('username',)
        labels = {
            'username': 'Foydalanuvchi nomi',
        }
        widgets = {
            'username': forms.TextInput(attrs={'placeholder': 'Foydalanuvchi nomi'}),
        }
        help_texts = {k: "" for k in fields}  # ⚡ Bu yordamchi matnlarni olib tashlaydi
