from django.db import models

# Create your models here.

class Product(models.Model):
    name = models.CharField(max_length=120)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)   

    # def __str__(self):
    #     return self.name

Product.objects.all().filter(stock__gt=0, stock__lt=50, stock=0)