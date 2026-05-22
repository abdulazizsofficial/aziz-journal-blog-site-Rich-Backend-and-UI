from django import forms
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from blog_app.models import *

class RegistrationForm(UserCreationForm):
    class Meta:
        model=BlogUserModel
        fields=['username','email','profile_image','password1','password2','role',]

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model=BlogUserModel
        fields=['username','email','profile_image',]
        exclude=['role']
        
        
class LoginForm(AuthenticationForm):
    pass

class CategoryForm(forms.ModelForm):
    class Meta:
        model=CategoryModel
        fields='__all__'

class PostForm(forms.ModelForm):
    class Meta:
        model=PostModel
        fields='__all__'
        exclude=['author']

class CommentForm(forms.ModelForm):
    class Meta:
        model=CommentModel
        fields='__all__'
        exclude=['post','author']
