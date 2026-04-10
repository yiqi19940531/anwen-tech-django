from django import forms
from activities.models import Activity


class ActivityForm(forms.ModelForm):
    class Meta:
        model = Activity
        fields = ['name', 'content', 'start_time', 'end_time', 'budget', 'location', 'organizer']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control form-input-tech',
                'placeholder': '请输入活动名称',
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control form-input-tech',
                'rows': 5,
                'placeholder': '请输入活动内容',
            }),
            'start_time': forms.DateTimeInput(attrs={
                'class': 'form-control form-input-tech',
                'type': 'datetime-local',
            }, format='%Y-%m-%dT%H:%M'),
            'end_time': forms.DateTimeInput(attrs={
                'class': 'form-control form-input-tech',
                'type': 'datetime-local',
            }, format='%Y-%m-%dT%H:%M'),
            'budget': forms.NumberInput(attrs={
                'class': 'form-control form-input-tech',
                'step': '0.01',
                'min': '0.01',
                'placeholder': '请输入活动经费',
            }),
            'location': forms.TextInput(attrs={
                'class': 'form-control form-input-tech',
                'placeholder': '请输入活动地点 (可选)',
            }),
            'organizer': forms.TextInput(attrs={
                'class': 'form-control form-input-tech',
                'placeholder': '请输入负责人 (可选)',
            }),
        }
        error_messages = {
            'name': {'required': '活动名称不能为空'},
            'content': {'required': '活动内容不能为空'},
            'start_time': {'required': '开始时间不能为空'},
            'end_time': {'required': '结束时间不能为空'},
            'budget': {'required': '经费不能为空'},
        }

    def clean(self):
        cleaned_data = super().clean()
        start_time = cleaned_data.get('start_time')
        end_time = cleaned_data.get('end_time')
        if start_time and end_time and end_time < start_time:
            self.add_error('end_time', '结束时间不能早于开始时间')
        return cleaned_data
