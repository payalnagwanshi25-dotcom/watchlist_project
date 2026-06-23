from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from django.db.models import Q

from .models import Genre, Movie
from .forms import GenreForm, MovieForm

# Create your views here.

def index(request):
    """ The home page for the Watchlist App. """
    return render(request, 'watchlist/index.html')


@login_required
def genres(request):
    """Show all genres belonging to the user OR any genre that has public movies."""
    # Show genres the user owns, OR genres that contain at least one public movie
    genres = Genre.objects.filter(
        Q(owner=request.user) | Q(movie__is_public=True)
    ).distinct().order_by('date_added')
    
    context = {'genres': genres}
    return render(request, 'watchlist/genres.html', context)


@login_required
def genre(request, genre_id):
    """Show a specific genre. Owner sees everything; others see only public movies."""
    # Allow entry if they own it OR if the genre has public elements available
    genre = get_object_or_404(Genre, id=genre_id)
    
    if genre.owner == request.user:
        # The owner sees all their personal movies for this genre
        movies = genre.movie_set.order_by('-date_added')
    else:
        # Other users ONLY see movies marked as public
        movies = genre.movie_set.filter(is_public=True).order_by('-date_added')

    context = {'genre': genre, 'movies': movies}
    return render(request, 'watchlist/genre.html', context)


@login_required
def new_genre(request):
    """ Add a new genre linked to the current user."""
    if request.method != 'POST':
        form = GenreForm()
    else:
        form = GenreForm(data=request.POST)
        if form.is_valid():
            new_genre = form.save(commit=False)
            new_genre.owner = request.user  
            new_genre.save()
            return HttpResponseRedirect(reverse('watchlist:genres'))
        
    context = {'form': form}
    return render(request, 'watchlist/new_genre.html', context)


@login_required
def new_movie(request, genre_id):
    """Add a new movie entry (STRICT check: Only the genre owner can add)."""
    # This prevents visitors from adding movies to someone else's genre list
    genre = get_object_or_404(Genre, id=genre_id, owner=request.user)
    
    if request.method != 'POST':
        form = MovieForm()
    else:
        form = MovieForm(data=request.POST)
        if form.is_valid():
            new_movie = form.save(commit=False)
            new_movie.genre = genre
            new_movie.save()
            return HttpResponseRedirect(reverse('watchlist:genre', args=[genre_id]))
            
    context = {'genre': genre, 'form': form}
    return render(request, 'watchlist/new_movie.html', context)


@login_required
def delete_movie(request, movie_id):
    """Delete a movie (STRICT check: Only the genre owner can delete)."""
    movie = get_object_or_404(Movie, id=movie_id, genre__owner=request.user)
    genre_id = movie.genre.id  
    movie.delete()
    return HttpResponseRedirect(reverse('watchlist:genre', args=[genre_id]))


@login_required
def delete_genre(request, genre_id):
    """Delete a genre (STRICT check: Only the owner can delete)."""
    genre = get_object_or_404(Genre, id=genre_id, owner=request.user)
    genre.delete()
    return HttpResponseRedirect(reverse('watchlist:genres'))