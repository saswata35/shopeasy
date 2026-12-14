from django.db import models

from django.conf import settings

# from accounts.models import Account

from products.models import Product

# Create your models here.

class Order(models.Model):
    
    # name = models.CharField(max_length=120)
    
    # description = models.TextField(blank=True)
    
    # price = models.DecimalField(max_digits=10, decimal_places=2)
    
    # stock = models.PositiveIntegerField(default=0)   
    
    # is_active = models.BooleanField(default=True)
    
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        DELIVERED = "delivered", "Delivered"
        CANCELLED = "cancelled", "Cancelled"

    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name="orders",
    )
    
    status = models.CharField(
        max_length=10, 
        choices=Status.choices, 
        default=Status.PENDING,
    )
   
    created_at = models.DateTimeField(auto_now_add=True)
    
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Order #{self.pk} ({self.status})"

class OrderItem(models.Model):
    order = models.ForeignKey(
        Order, 
        on_delete=models.CASCADE, 
        related_name="items",
    )
    
    product = models.ForeignKey(
        Product, 
        on_delete=models.PROTECT,
    )

    quantity = models.PositiveIntegerField()

    # unit_price = models.DecimalField(max_digits=10, decimal_places=2)

    def line_total(self):
        return self.product.price * self.quantity

    def __str__(self):
        return f"Order #{self.order.pk} ({self.product.name})"