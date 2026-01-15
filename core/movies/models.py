from django.db import models


class Movie(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    release_year = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    rating = models.PositiveIntegerField()
    director = models.CharField(max_length=150)
    lead_actor = models.CharField(max_length=150)
    lead_actress = models.CharField(max_length=150)
    ja_assisti = models.CharField(max_length=150)

    def __str__(self):
        return self.title
