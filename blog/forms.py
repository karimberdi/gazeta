from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import CustomUser, Comment, Article

class SignUpForm(UserCreationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={
        "class":"form-control",
        "placeholder":"Username"
    }))
    password1 = forms.CharField(widget=forms.PasswordInput(attrs={
        "class":"form-control",
        "placeholder":"Password"
    }))
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={
        "class":"form-control",
        "placeholder":"Re-Password"
    }))

    class Meta:
        model = CustomUser
        fields = ("username",'password1','password2')


class SignInForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={
        "class":"form-control",
        "placeholder":"Username"
    }))
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        "class":"form-control",
        "placeholder":"Password"
    }))


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['title']
        widgets = {
            "title": forms.Textarea(attrs={
                "class":"form-control",
                "rows":3,
            })
        }

class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'info', 'image', 'category']
        widgets = {
            "title": forms.TextInput(attrs={
                "class":"form-control",
                "placeholder":"title"
            }),
            "info": forms.Textarea(attrs={
                "class":"form-control",
                "placeholder":"information"
            }),
            "image": forms.FileInput(attrs={
                "class":"form-control",
            }),
            "category": forms.Select(attrs={
                "class":"form-control",
            })
        }


