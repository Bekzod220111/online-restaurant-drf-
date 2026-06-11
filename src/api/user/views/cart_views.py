from rest_framework.generics import ListAPIView, CreateAPIView, UpdateAPIView, DestroyAPIView
from apps.order.models import Cart
from api.user.serializers import cart_serializers

class CartListAPIView(ListAPIView):
    queryset = Cart.objects.all()
    serializer_class = cart_serializers.CartListSerializer

class CartCreateAPIView(CreateAPIView):
    queryset = Cart.objects.all()
    serializer_class = cart_serializers.CartListSerializer

class CartUpdateAPIView(UpdateAPIView):
    queryset = Cart.objects.all()
    serializer_class = cart_serializers.CartListSerializer

class CartDeleteAPIView(DestroyAPIView):
    queryset = Cart.objects.all()
    serializer_class = cart_serializers.CartListSerializer