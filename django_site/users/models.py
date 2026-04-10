from django.db import models
from django.core.validators import MinLengthValidator


class SiteUser(models.Model):
    username = models.CharField(
        '用户名', max_length=20, unique=True,
        validators=[MinLengthValidator(3, message='用户名至少需要3个字符')]
    )
    email = models.EmailField('邮箱')
    password = models.CharField('密码', max_length=128)
    created_at = models.DateTimeField('注册时间', auto_now_add=True)

    class Meta:
        verbose_name = '用户'
        verbose_name_plural = '用户'

    def __str__(self):
        return self.username
