from django.shortcuts import render

from .models import Genre

from django.http import HttpResponseRedirect
from django.urls import reverse

from .forms import GenreForm, MovieForm

from .models import Genre, Movie

from django.contrib.auth.decorators import login_required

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

@login_required
def new_genre(request):
    """ Add a new genre."""
    if request.method != 'POST':
        # No data submitted; create a blank form.
        form = GenreForm()

    else:
        # Post data submitted; process data.
        form = GenreForm(data=request.POST)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse('watchlist:genres'))
        
    # Display a blank or invalid form.
    context = {'form':form}
    return render(request, 'watchlist/new_genre.html', context)


@login_required
def new_movie(request, genre_id):
    """Add a new movie entry for a particular genre."""
    genre = Genre.objects.get(id=genre_id)
    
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
    """Fetch a movie by its ID and delete it."""
    movie = Movie.objects.get(id=movie_id)
    genre_id = movie.genre.id  # Save the genre ID to redirect back to the same page
    movie.delete()
    return HttpResponseRedirect(reverse('watchlist:genre', args=[genre_id]))

@login_required
def delete_genre(request, genre_id):
    """Fetch a genre by its ID and delete it along with its movies."""
    genre = Genre.objects.get(id=genre_id)
    genre.delete()
    return HttpResponseRedirect(reverse('watchlist:genres'))