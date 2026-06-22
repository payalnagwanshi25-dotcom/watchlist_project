from django import forms
from .models import Genre, Movie  # <-- Add Movie here

class GenreForm(forms.ModelForm):
    class Meta:
        model = Genre
        fields = ['name']
        labels = {'name': ''}

# Add this new class at the bottom:
class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ['title', 'review']
        labels = {'title': 'Movie Title:', 'review': 'Your Review:'}
        widgets = {'review': forms.Textarea(attrs={'cols': 80, 'rows': 3})}