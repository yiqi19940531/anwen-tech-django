from django.shortcuts import render, redirect, get_object_or_404
from users.forms import UserRegisterForm
from users.models import SiteUser


def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            SiteUser.objects.create(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password'],
            )
            request.session['registered_username'] = form.cleaned_data['username']
            return redirect('register_success')
        return render(request, 'users/register.html', {'form': form})
    form = UserRegisterForm()
    return render(request, 'users/register.html', {'form': form})


def register_success(request):
    username = request.session.pop('registered_username', None)
    return render(request, 'users/register_success.html', {'username': username})


def profile(request, username):
    user = get_object_or_404(SiteUser, username=username)
    return render(request, 'users/profile.html', {'profile_user': user})
