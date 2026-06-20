from django.shortcuts import render

# Create your views here.
def index(request):
    """ The home page for the Watchlist App. """
    return render(request, 'watchlist/index.html')