from django.db import models
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError
from decimal import Decimal


class Activity(models.Model):
    name = models.CharField('活动名称', max_length=200)
    content = models.TextField('活动内容')
    start_time = models.DateTimeField('开始时间')
    end_time = models.DateTimeField('结束时间')
    budget = models.DecimalField(
        '经费', max_digits=12, decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'), message='经费必须大于0')]
    )
    location = models.CharField('地点', max_length=200, blank=True, default='')
    organizer = models.CharField('负责人', max_length=100, blank=True, default='')
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        ordering = ['-start_time']
        verbose_name = '活动'
        verbose_name_plural = '活动'

    def __str__(self):
        return self.name

    def clean(self):
        super().clean()
        if self.start_time and self.end_time and self.end_time < self.start_time:
            raise ValidationError({'end_time': '结束时间不能早于开始时间'})

    @property
    def status(self):
        from django.utils import timezone
        import datetime
        now = datetime.datetime.now()
        if self.end_time and now > self.end_time:
            return 'ended'
        elif self.start_time and now >= self.start_time:
            return 'ongoing'
        return 'upcoming'

    @property
    def status_label(self):
        labels = {'ended': '已结束', 'ongoing': '进行中', 'upcoming': '未开始'}
        return labels.get(self.status, '')

    @property
    def status_color(self):
        colors = {'ended': 'secondary', 'ongoing': 'success', 'upcoming': 'primary'}
        return colors.get(self.status, 'secondary')
