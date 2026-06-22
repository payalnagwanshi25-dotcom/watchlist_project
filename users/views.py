from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm

def register(request):
    """Register a brand new user account."""
    if request.method != 'POST':
        # Display a blank registration form
        form = UserCreationForm()
    else:
        # Process completed registration data
        form = UserCreationForm(data=request.POST)
        if form.is_valid():
            new_user = form.save()
            # Log the new user in automatically and send them home
            login(request, new_user)
            return redirect('watchlist:genres')

    context = {'form': form}
    return render(request, 'registration/register.html', context)

# Create your views here.
