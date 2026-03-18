from django.db import models

# Create your models here
class RegisterDB(models.Model):
    UserName = models.CharField(max_length=100, null=True, blank=True)
    Email = models.EmailField(max_length=100, null=True, blank=True)
    Password = models.CharField(max_length=100, null=True, blank=True)

class ContactDB(models.Model):
    ContactName = models.CharField(max_length=100, null=True, blank=True)
    ContactEmail = models.EmailField(max_length=100, null=True, blank=True)
    ContactSubject = models.CharField(max_length=100, null=True, blank=True)
    ContactMessage = models.CharField(max_length=100, null=True, blank=True)

class CartDB(models.Model):
    User_Name = models.CharField(max_length=100, null=True, blank=True)
    Product_Name = models.CharField(max_length=100, null=True, blank=True)
    Quantity = models.IntegerField(null=True, blank=True)
    Price = models.IntegerField(null=True, blank=True)
    Size = models.CharField(max_length=100, null=True, blank=True)
    TotalPrice = models.IntegerField(null=True, blank=True)

class PaymentDB(models.Model):
    User_Name = models.CharField(max_length=100, null=True, blank=True)
    Product_Name = models.CharField(max_length=100, null=True, blank=True)
    Size = models.CharField(max_length=100, null=True, blank=True)
    TotalPrice = models.IntegerField(null=True, blank=True)
    Card_Number = models.IntegerField(null=True, blank=True)
    Cardholders_Name = models.CharField(max_length=100, null=True, blank=True)
    Billing_Address = models.CharField(max_length=100, null=True, blank=True)
    Mobile = models.IntegerField(null=True, blank=True)
    Cvc = models.IntegerField(null=True, blank=True)
    Expiration_Date = models.IntegerField(null=True, blank=True)
