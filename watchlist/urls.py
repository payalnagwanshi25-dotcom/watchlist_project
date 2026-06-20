from django.urls import path
from . import views

app_name = 'watchlist'

urlpatterns = [
    # Home page
    path('', views.index, name='index'),
    # Page that shows all genres
    path('genres/', views.genres, name='genres'),

    path('genres/<int:genre_id>', views.genre, name='genre'),
]
