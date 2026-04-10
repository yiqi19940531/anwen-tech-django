from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from activities.models import Activity
from activities.forms import ActivityForm


def activity_list(request):
    all_activities = Activity.objects.all()
    return render(request, 'activities/list.html', {'activities': all_activities})


def activity_create(request):
    if request.method == 'POST':
        form = ActivityForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '活动创建成功!')
            return redirect('activity_list')
        return render(request, 'activities/form.html', {'form': form, 'is_edit': False})
    form = ActivityForm()
    return render(request, 'activities/form.html', {'form': form, 'is_edit': False})


def activity_detail(request, pk):
    activity = get_object_or_404(Activity, pk=pk)
    return render(request, 'activities/detail.html', {'activity': activity})


def activity_update(request, pk):
    activity = get_object_or_404(Activity, pk=pk)
    if request.method == 'POST':
        form = ActivityForm(request.POST, instance=activity)
        if form.is_valid():
            form.save()
            messages.success(request, '活动更新成功!')
            return redirect('activity_list')
        return render(request, 'activities/form.html', {'form': form, 'is_edit': True, 'activity': activity})
    form = ActivityForm(instance=activity)
    return render(request, 'activities/form.html', {'form': form, 'is_edit': True, 'activity': activity})


def activity_delete(request, pk):
    activity = get_object_or_404(Activity, pk=pk)
    if request.method == 'POST':
        activity.delete()
        messages.success(request, '活动已删除!')
        return redirect('activity_list')
    return redirect('activity_list')
