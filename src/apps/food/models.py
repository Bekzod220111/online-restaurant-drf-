from django.db import models

# Create your models here.
class FoodCategory(models.Model):
    name_uz = models.CharField(max_length=100)
    name_ru = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name_uz

    
class Food(models.Model):
    category = models.ForeignKey(FoodCategory, on_delete=models.CASCADE, related_name='food')
    name_uz = models.CharField(max_length=255)
    name_ru = models.CharField(max_length=255)
    price = models.IntegerField(default=0)
    desc_uz = models.TextField(blank=True, null=True)
    desc_ru = models.TextField(blank=True, null=True)
    image = models.ImageField(blank=True, upload_to='food/')
    is_active = models.BooleanField(default=True)
    is_spicy = models.BooleanField(default=True)
    calories = models.PositiveSmallIntegerField(default=1)


    def __str__(self):
        return self.name_uz