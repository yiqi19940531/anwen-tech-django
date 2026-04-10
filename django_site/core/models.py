from django.db import models


class CompanyInfo(models.Model):
    name = models.CharField('公司名称', max_length=100)
    intro = models.TextField('公司简介')
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '公司信息'
        verbose_name_plural = '公司信息'

    def __str__(self):
        return self.name


class ServiceItem(models.Model):
    title = models.CharField('服务标题', max_length=100)
    description = models.TextField('服务描述')
    icon_class = models.CharField('图标类名', max_length=50, default='bi-gear')
    order = models.IntegerField('排序', default=0)

    class Meta:
        ordering = ['order']
        verbose_name = '服务项目'
        verbose_name_plural = '服务项目'

    def __str__(self):
        return self.title


class News(models.Model):
    title = models.CharField('标题', max_length=200)
    content = models.TextField('内容')
    date = models.DateField('发布日期')
    created_at = models.DateTimeField('创建时间', auto_now_add=True)

    class Meta:
        ordering = ['-date', '-id']
        verbose_name = '新闻'
        verbose_name_plural = '新闻'

    def __str__(self):
        return self.title
