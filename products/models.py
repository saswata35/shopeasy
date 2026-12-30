from django.db import models
from django.db.models import Q

# Create your models here.
# class enum:
#     PENDING = "pending"
#     SUCCESS = "success"

# enum.PENDING

class Category(models.Model):

    # Single -> category

    # Plural -> categories

    name = models.CharField(max_length=80, unique=True)

    # ID : 326

    # Name : Home Essentials

    # Slug : home-essentials

# https://shopeasy.com/c/326

# https://shopeasy.com/c/home-essentials

    slug = models.SlugField(unique=True)

    class Meta:
        verbose_name_plural = "categories"
        ordering = ["name"]

    def __str__(self):
        return self.name
class Product(models.Model):

    # Single -> product

    # Plural -> products

    category = models.ForeignKey(
        Category, 
        # on_delete=models.CASCADE, 
        # on_delete = models.SET_DEFAULT,
        on_delete = models.PROTECT,
        # default="others",
        related_name="products",
    )

    # SE -> ShopEasy

    # SE-STRY-141216-0001
    # SE-ABCD-DDMMYY-XXXXX

    sku = models.CharField(max_length=25, unique=True)
   
    name = models.CharField(max_length=120)
   
    description = models.TextField(blank=True)
   
    price = models.DecimalField(max_digits=10, decimal_places=2)
   
    stock = models.PositiveIntegerField(default=0)   
   
    is_active = models.BooleanField(default=True)
   
    created_at = models.DateTimeField(auto_now_add=True)
   
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

        constraints = [
            models.CheckConstraint(
                condition=models.Q(price__gte=0),
                name="product_price_gte_0",
            )
        ]
        
   
    def __str__(self):
        return self.name

# Product.objects.all().filter(stock__gt=0, stock__lt=50, stock=0)

# Product.objects.filters(price_lt=20, stock_gt=300)

# Product.objects.filter(Q(price_lt=20) | Q(stock_gt=300)) - TILDE

# Product.objects.filter(Q(is_active=True) & ~Q(stock=0)) # AND NOT