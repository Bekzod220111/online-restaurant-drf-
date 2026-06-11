from rest_framework.generics import ListAPIView, CreateAPIView, UpdateAPIView, DestroyAPIView
from apps.food.models import FoodCategory
from api.user.serializers import food_category_serializers

class FoodCategoryListAPIView(ListAPIView):
    queryset = FoodCategory.objects.all()
    serializer_class = food_category_serializers.FoodCategoryListSerializer

class FoodCategoryCreateAPIView(CreateAPIView):
    queryset = FoodCategory.objects.all()
    serializer_class = food_category_serializers.FoodCategoryListSerializer

class FoodCategoryUpdateAPIView(UpdateAPIView):
    queryset = FoodCategory.objects.all()
    serializer_class = food_category_serializers.FoodCategoryListSerializer

class FoodCategoryDeleteAPIView(DestroyAPIView):
    queryset = FoodCategory.objects.all()
    serializer_class = food_category_serializers.FoodCategoryListSerializer