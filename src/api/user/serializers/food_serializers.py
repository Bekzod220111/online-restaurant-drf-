from rest_framework.serializers import ModelSerializer
from apps.food.models import Food

class FoodListSerializer(ModelSerializer):

    class Meta:
        model = Food
        fields = '__all__'
