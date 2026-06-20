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