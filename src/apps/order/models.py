from django.db import models
from apps.food.models import Food
from apps.users.models import User
# Create your models here.
class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    food = models.ForeignKey(Food, on_delete=models.CASCADE)
    amount = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.user.first_name} - {self.product.name_uz}"

class OrderStatus(models.TextChoices):
    NEW = 'new', 'Yangi'
    IN_PROGRESS = 'in_progress', 'Jarayonds'
    COMPLATED = 'completed', 'Tayyor'
    CANCELLED = 'cancelled', 'Otmen'

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    total_price = models.IntegerField(default=0)
    address = models.CharField(max_length=500)
    table_number = models.PositiveIntegerField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=OrderStatus.choices, default=OrderStatus.NEW)

    def __str__(self):
        return f"{self.id} - {self.user.first_name}"

class OrderItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    food = models.ForeignKey(Food, on_delete=models.CASCADE)
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    amount = models.PositiveIntegerField(default=1)
    total_price = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.product.name_uz} ({self.amount})"
