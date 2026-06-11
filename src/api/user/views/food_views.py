from rest_framework.generics import ListAPIView, CreateAPIView, UpdateAPIView, DestroyAPIView
from apps.food.models import Food
from api.user.serializers import food_serializers

class FoodListAPIView(ListAPIView):
    queryset = Food.objects.all()
    serializer_class = food_serializers.FoodListSerializer

class FoodCreateAPIView(CreateAPIView):
    queryset = Food.objects.all()
    serializer_class = food_serializers.FoodListSerializer

class FoodUpdateAPIView(UpdateAPIView):
    queryset = Food.objects.all()
    serializer_class = food_serializers.FoodListSerializer

class FoodDeleteAPIView(DestroyAPIView):
    queryset = Food.objects.all()
    serializer_class = food_serializers.FoodListSerializer