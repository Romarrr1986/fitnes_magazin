from django.db import models

from sport_magazin.users.models import User
from sport_magazin.content.models import VideoWorkout

# Create your models here.
class WorkoutRecomendation(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    user_query = models.TextField()
    ai_response = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

class UserInteraction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    video=models.ForeignKey(VideoWorkout, on_delete=models.CASCADE)
    interaction_type = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
