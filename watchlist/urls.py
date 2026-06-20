from django.urls import path
from . import views

app_name = 'watchlist'

urlpatterns = [
    # Home page
    path('', views.index, name='index'),
]
