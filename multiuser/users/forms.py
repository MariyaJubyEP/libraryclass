from django import forms
from django.contrib.auth.forms import UserCreationForm
from users.models import CustomUser


class SignupForm(UserCreationForm):
    gender_choices=(('male','Male'),('female','Female'))
    role_choices=(('student','Student'),('teacher','Teacher'))
    gender=forms.ChoiceField(choices=gender_choices,widget=forms.RadioSelect)
    role=forms.ChoiceField(choices=role_choices)

    class Meta:
        model=CustomUser
        fields=['username','password1','password2','email','phone','gender','role']


class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)
