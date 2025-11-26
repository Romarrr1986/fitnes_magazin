from django.db import models

# Create your models here.
class EquipmentCategory(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField()

class Equipment(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField()
    description = models.TextField()
    price= models.IntegerField()
    image = models.URLField()
    stock = models.IntegerField()
    category = models.ForeignKey(EquipmentCategory, on_delete=models.CASCADE)
    is_available=models.BooleanField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

