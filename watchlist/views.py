from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.contrib.auth.decorators import login_required

from .models import Genre, Movie
from .forms import GenreForm, MovieForm

# Create your views here.

def index(request):
    """ The home page for the Watchlist App. """
    return render(request, 'watchlist/index.html')


@login_required
def genres(request):
    """Show all movie genres belonging to the current user."""
    # Only pull genres that belong to the logged-in user
    genres = Genre.objects.filter(owner=request.user).order_by('date_added')
    context = {'genres': genres}
    return render(request, 'watchlist/genres.html', context)


@login_required
def genre(request, genre_id):
    """Show a specific genre and all its movies (Only if owned by the user)."""
    # get_object_or_404 ensures user can't look at someone else's genre ID
    genre = get_object_or_404(Genre, id=genre_id, owner=request.user)
    movies = genre.movie_set.order_by('-date_added')

    context = {'genre': genre, 'movies': movies}
    return render(request, 'watchlist/genre.html', context)


@login_required
def new_genre(request):
    """ Add a new genre linked to the current user."""
    if request.method != 'POST':
        # No data submitted; create a blank form.
        form = GenreForm()
    else:
        # Post data submitted; process data.
        form = GenreForm(data=request.POST)
        if form.is_valid():
            new_genre = form.save(commit=False)
            new_genre.owner = request.user  # Automatically tag this genre with the logged-in user
            new_genre.save()
            return HttpResponseRedirect(reverse('watchlist:genres'))
        
    # Display a blank or invalid form.
    context = {'form': form}
    return render(request, 'watchlist/new_genre.html', context)


@login_required
def new_movie(request, genre_id):
    """Add a new movie entry for a particular genre (verifying user ownership)."""
    # Double check that the user actually owns this genre before letting them add a movie to it
    genre = get_object_or_404(Genre, id=genre_id, owner=request.user)
    
    if request.method != 'POST':
        # No data submitted; create a blank form.
        form = MovieForm()
    else:
        # POST data submitted; process data.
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
    """Fetch a movie by its ID and delete it (only if it belongs to the logged-in user)."""
    # Use the movie's genre owner field to verify ownership
    movie = get_object_or_404(Movie, id=movie_id, genre__owner=request.user)
    genre_id = movie.genre.id  
    movie.delete()
    return HttpResponseRedirect(reverse('watchlist:genre', args=[genre_id]))


@login_required
def delete_genre(request, genre_id):
    """Fetch a genre by its ID and delete it along with its movies (only if owned by the user)."""
    genre = get_object_or_404(Genre, id=genre_id, owner=request.user)
    genre.delete()
    return HttpResponseRedirect(reverse('watchlist:genres'))