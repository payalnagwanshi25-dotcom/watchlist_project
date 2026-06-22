from django.urls import path
from . import views

app_name = 'watchlist'

urlpatterns = [
    # Home page
    path('', views.index, name='index'),
    
    # Genres and individual genre details
    path('genres/', views.genres, name='genres'),
    path('genres/<int:genre_id>/', views.genre, name='genre'),

    # Forms for adding new entries
    path('new_genre/', views.new_genre, name='new_genre'),
    path('new_movie/<int:genre_id>/', views.new_movie, name='new_movie'),

    # Deletion endpoints
    path('delete_movie/<int:movie_id>/', views.delete_movie, name='delete_movie'),
    path('delete_genre/<int:genre_id>/', views.delete_genre, name='delete_genre'),
]