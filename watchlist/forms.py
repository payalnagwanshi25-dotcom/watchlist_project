from django import forms
from .models import Genre, Movie

class GenreForm(forms.ModelForm):
    class Meta:
        model = Genre
        fields = ['name']
        labels = {'name': ''}

class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        # Added 'link' and 'is_public' fields here
        fields = ['title', 'review', 'link', 'is_public']
        labels = {
            'title': 'Movie Title:', 
            'review': 'Your Review:',
            'link': 'Trailer or Info Link (Optional):',
            'is_public': 'Make this review public for other users to see'
        }
        widgets = {
            'review': forms.Textarea(attrs={'cols': 80, 'rows': 3}),
            'link': forms.URLInput(attrs={'placeholder': 'https://example.com'}),
            'is_public': forms.CheckboxInput(attrs={'class': 'form-check-input'})
        }