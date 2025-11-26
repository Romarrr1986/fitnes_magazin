from django.db import models

# Create your models here.

class User(models.Model):
    username = models.CharField(max_length=20)
    date_of_birth = models.DateField()
    avatar= models.ImageField(upload_to="avatar")
    bio = models.TextField()
    fitness_goal= models.IntegerField()
    fitness_level = models.IntegerField()