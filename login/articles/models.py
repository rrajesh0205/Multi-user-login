from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User  # Import User

class Article(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)  # Add this field
    title = models.CharField(max_length=100)
    body = models.TextField()
    img = models.ImageField(upload_to='pics', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('home', kwargs={'pk': self.pk})