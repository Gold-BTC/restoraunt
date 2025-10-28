from django.db import models

class Category (models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)

class Dish (models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    price = models.FloatField()
    photo = models.ImageField()
    availability = models.CharField(max_length=3)



