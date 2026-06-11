from rest_framework.serializers import ModelSerializer
from apps.food.models import FoodCategory

class FoodCategoryListSerializer(ModelSerializer):

    class Meta:
        model = FoodCategory
        fields = '__all__'

