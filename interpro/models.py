from django.db import models
from django.contrib.auth.models import User


# Create your models here.
# from django.contrib.auth.models import User

class Food(models.Model):
    name=models.CharField(max_length=30)
    price=models.DecimalField(max_digits=1000, decimal_places=2)
    category=models.CharField(max_length=30)
    description= models.TextField()
    image= models.ImageField(upload_to='foods/')
    available=models.BooleanField(default=True)

    def __str__(self):
        return self.name
    

class Cart(models.Model):
    user= models.ForeignKey(User, on_delete=models.CASCADE)
    food=models.ForeignKey(Food,on_delete=models.CASCADE)
    quantity=models.PositiveBigIntegerField(default=1)
    @property           #This converts method into attribute.
    def subtotal(self):
        return self.food.price * self.quantity 
    
class Order(models.Model):
    user= models.ForeignKey(User, on_delete=models.CASCADE)
    total_amount= models.DecimalField(max_digits=1000, decimal_places=2)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order {self.id}"
    
class OrderItem(models.Model):
    order=models.ForeignKey(Order, on_delete=models.CASCADE,related_name='items')
    food=models.ForeignKey(Food, on_delete=models.CASCADE)
    quantity= models.PositiveIntegerField()
    price=models.DecimalField(max_digits=1000, decimal_places=2)
    