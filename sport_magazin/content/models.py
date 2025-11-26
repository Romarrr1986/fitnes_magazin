from django.db import models

from sport_magazin.users.models import User


# Create your models here.
class Tag(models.Model):
    name = models.CharField(max_length=100)


class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField()
    description = models.TextField()

class VideoWorkout(models.Model):
    title = models.CharField(max_length=100)
    slug = models.SlugField()
    description = models.TextField()
    video_url=models.URLField()
    thumbnail=models.URLField()
    duration=models.IntegerField()
    difficulty=models.IntegerField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    tags = models.ManyToManyField(Tag)
    required_equipment=models.IntegerField()
    target_muscles=models.IntegerField()
    is_published=models.BooleanField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

class Article(models.Model):
    title = models.CharField(max_length=100)
    slug = models.SlugField()
    content=models.TextField()
    preview_image=models.URLField()
    category=models.ForeignKey(Category, on_delete=models.CASCADE)
    tags=models.ManyToManyField(Tag)
    author=models.ForeignKey(User, on_delete=models.CASCADE)
    is_published = models.BooleanField()
    views = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


