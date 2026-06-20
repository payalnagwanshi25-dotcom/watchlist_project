from django.shortcuts import render

from .models import Genre

# Create your views here.
def index(request):
    """ The home page for the Watchlist App. """
    return render(request, 'watchlist/index.html')

def genres(request):
    """Show all movie genres."""
    genres = Genre.objects.order_by('date_added')
    context = {'genres': genres}
    return render(request, 'watchlist/genres.html', context)

def genre(request, genre_id):
    """Show all movie genres. and all its movies."""
    genre = Genre.objects.get(id=genre_id)

    movies = genre.movie_set.order_by('-date_added')

    context = {'genre': genre, 'movies':movies}
    return render(request, 'watchlist/genre.html', context)