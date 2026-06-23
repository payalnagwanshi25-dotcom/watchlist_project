from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Genre(models.Model):
    """ A genre category for movies/shows (e.g., Sci-fi, Anime)."""
    name = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        """ Return a string representation of the model."""
        return self.name
    
class Movie(models.Model):
    """ A specific movie or show added to a genre. """
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    review = models.TextField()
    
    # ─── NEW FIELDS ADDED HERE ───
    link = models.URLField(blank=True, null=True)  # Optional link (e.g., IMDb, Trailer)
    is_public = models.BooleanField(default=False)  # Checkbox to share with everyone
    # ─────────────────────────────

    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        if len(self.review) > 50:
            return f"{self.title}:{self.review[:50]}..."
        return f"{self.title}:{self.review}"