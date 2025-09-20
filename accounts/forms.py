# accounts/forms.py

from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django.contrib.auth import get_user_model

CustomUser  = get_user_model()

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = CustomUser 
        fields = ('username', 'email')  # Add other fields if your CustomUser  has more

class CustomUserChangeForm(UserChangeForm):
    class Meta:
        model = CustomUser 
        fields = ('username', 'email')  # Add other fields as needed

class UserEditForm(forms.ModelForm):
    class Meta:
        model = CustomUser 
        fields = ['username', 'email']  # Add other fields as necessary
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Username'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
        }
