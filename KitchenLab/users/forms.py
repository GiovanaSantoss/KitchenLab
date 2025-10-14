from django import forms
from django.contrib.auth.models import User


class SimpleRegisterForm(forms.ModelForm):
    password1 = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'password']


class LoginForm(forms.ModelForm):
    pass
