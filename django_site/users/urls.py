from django.urls import path
from users import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('register/success/', views.register_success, name='register_success'),
    path('<str:username>/', views.profile, name='profile'),
]
