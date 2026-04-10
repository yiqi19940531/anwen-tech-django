from functools import wraps
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from core.models import CompanyInfo, ServiceItem, News
from users.models import SiteUser


def home(request):
    info = CompanyInfo.objects.first()
    services = ServiceItem.objects.all()[:3]
    news_list = News.objects.all()[:4]
    return render(request, 'core/index.html', {
        'info': info,
        'services': services,
        'news_list': news_list,
    })


def about(request):
    info = CompanyInfo.objects.first()
    return render(request, 'core/about.html', {'info': info})


def services(request):
    service_list = ServiceItem.objects.all()
    return render(request, 'core/services.html', {'services': service_list})


def news_list(request):
    all_news = News.objects.all()
    return render(request, 'core/news_list.html', {'news_list': all_news})


def news_detail(request, pk):
    news = get_object_or_404(News, pk=pk)
    return render(request, 'core/news_detail.html', {'news': news})


# --- Admin Panel ---

ADMIN_USER = '001'
ADMIN_PASS = '001'
ADMIN_SESSION_KEY = 'ADMIN_AUTH'


def admin_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.session.get(ADMIN_SESSION_KEY):
            return redirect('admin_login')
        return view_func(request, *args, **kwargs)
    return wrapper


def admin_login(request):
    if request.method == 'POST':
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')
        if username == ADMIN_USER and password == ADMIN_PASS:
            request.session[ADMIN_SESSION_KEY] = True
            return redirect('admin_dashboard')
        return render(request, 'admin_custom/login.html', {'error': '用户名或密码错误'})
    return render(request, 'admin_custom/login.html')


@admin_required
def admin_dashboard(request):
    users = SiteUser.objects.all()
    from activities.models import Activity
    return render(request, 'admin_custom/dashboard.html', {
        'users': users,
        'user_count': users.count(),
        'activity_count': Activity.objects.count(),
        'news_count': News.objects.count(),
    })


def admin_logout(request):
    request.session.pop(ADMIN_SESSION_KEY, None)
    return redirect('admin_login')
