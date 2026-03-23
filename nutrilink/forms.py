from django import forms
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from . models import User,Donation

class SigninForm(AuthenticationForm):
    class Meta:
        model = User
        fields = ['username','email','password']
        username = forms.Charfield(widget = forms.TextInput(attrs={
            'placeholder':'your surname',
            'class':'w-full py-4 px-6 rounded-xl',
        }))
        email = forms.Charfield(widget = forms.TextInput(attrs={
            'placeholder':'your email',
            'class':'w-full py-4 px-6 rounded-xl',
        }))
        password = forms.Charfield(widget = forms.TextInput(attrs={
            'placeholder':'your password',
            'class':'w-full py-4 px-6 rounded-xl',
        }))


class LoginForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username','email','password1','password2']
        username = forms.Charfield(widget = forms.TextInput(attrs={
            'placeholder':'your surname',
            'class':'w-full py-4 px-6 rounded-xl',
        }))
        email = forms.Charfield(widget = forms.TextInput(attrs={
            'placeholder':'your email',
            'class':'w-full py-4 px-6 rounded-xl',
        }))
        password1 = forms.Charfield(widget = forms.TextInput(attrs={
            'placeholder':'your password',
            'class':'w-full py-4 px-6 rounded-xl',
        }))
        password2 = forms.Charfield(widget = forms.TextInput(attrs={
            'placeholder':'repeat password',
            'class':'w-full py-4 px-6 rounded-xl',
        }))


class DonationForm(forms.ModelForm):
    class Meta:
        model = Donation
        fields = '__all__'
