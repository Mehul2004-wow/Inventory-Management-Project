from django.db import models
from django.utils import timezone

class Category(models.Model):
    name = models.CharField(max_length=100,unique=True,help_text="Enter category name (e.g., Electronics, Clothing)")
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.name                   


class Product(models.Model):
    name = models.CharField(max_length=200, help_text="Product name (e.g., Laptop Dell Inspiron)")
    category = models.ForeignKey(Category, on_delete=models.CASCADE,related_name='products',help_text="Select the category of this product")
    quantity = models.PositiveIntegerField(default=0,help_text="Current stock quantity (e.g., 25)")
    price = models.DecimalField(max_digits=10,decimal_places=2,help_text="Price per unit (e.g., 45999.99)")
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)   
    
    def __str__(self):
        return f"{self.name} ({self.category.name})"


    def is_low_stock(self):
        """Returns True if quantity is less than 5"""
        return self.quantity < 5