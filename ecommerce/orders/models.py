from django.db import models
from django.contrib.auth.models import User
from products.models import Product


class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    order_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=50, default='Pending')
    full_name = models.CharField(max_length=100, default='Not Provided')
    phone = models.CharField(max_length=15, default='0000000000')
    address = models.TextField(default='Not Provided')
    city = models.CharField(max_length=100, default='Not Provided')
    state = models.CharField(max_length=100, default='Not Provided')
    pincode = models.CharField(max_length=10, default='000000')

    def __str__(self):
        return f"Order {self.id}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.product.product_name
    
    
    