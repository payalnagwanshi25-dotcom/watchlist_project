from django.urls import path, include
from . import views

app_name = 'users'

urlpatterns = [
    # Include Django's built-in authentication views (login, logout)
    path('', include('django.contrib.auth.urls')),
    # Custom registration page
    path('register/', views.register, name='register'),
]