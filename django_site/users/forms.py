from django import forms
from users.models import SiteUser


class UserRegisterForm(forms.Form):
    username = forms.CharField(
        label='用户名',
        min_length=3, max_length=20,
        error_messages={
            'required': '用户名不能为空',
            'min_length': '用户名至少需要3个字符',
            'max_length': '用户名不能超过20个字符',
        },
        widget=forms.TextInput(attrs={
            'class': 'form-control form-input-tech',
            'placeholder': '请输入用户名 (3-20个字符)',
        })
    )
    email = forms.EmailField(
        label='邮箱',
        error_messages={
            'required': '邮箱不能为空',
            'invalid': '请输入有效的邮箱地址',
        },
        widget=forms.EmailInput(attrs={
            'class': 'form-control form-input-tech',
            'placeholder': '请输入邮箱地址',
        })
    )
    password = forms.CharField(
        label='密码',
        min_length=6,
        error_messages={
            'required': '密码不能为空',
            'min_length': '密码至少需要6个字符',
        },
        widget=forms.PasswordInput(attrs={
            'class': 'form-control form-input-tech',
            'placeholder': '请输入密码 (至少6个字符)',
        })
    )

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if SiteUser.objects.filter(username=username).exists():
            raise forms.ValidationError('该用户名已被注册')
        return username
