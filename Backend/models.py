from django.db import models

# Create your models here.
class Categorydb(models.Model):
    CategoryName = models.CharField(max_length=50, null=True, blank=True)
    Description = models.CharField(max_length=100, null=True, blank=True)
    Image = models.ImageField(upload_to="Category Image", null=True, blank=True)

class Productdb(models.Model):
    CategoryName = models.CharField(max_length=50, null=True, blank=True)
    ProductName = models.CharField(max_length=50, null=True, blank=True)
    Price = models.IntegerField(null=True, blank=True)
    Description = models.CharField(max_length=100, null=True, blank=True)
    Image = models.ImageField(upload_to="Product Image", null=True, blank=True)