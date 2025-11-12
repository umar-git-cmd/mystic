from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

class Category(models.Model):
    category = models.CharField(max_length=30, unique=True)

    def __str__(self):
        return self.category

class Product(models.Model):
    product_name = models.CharField(max_length=100)
    price = models.PositiveIntegerField()
    phone_number = PhoneNumberField()
    description = models.TextField()
    product_type = models.BooleanField( )
    created_date = models.DateField(auto_now_add=True)
    image = models.ImageField( null=True, blank=True)

    def __str__(self):
        return self.product_name
