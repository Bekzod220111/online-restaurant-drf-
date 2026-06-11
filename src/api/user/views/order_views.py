from rest_framework.generics import ListAPIView, CreateAPIView, UpdateAPIView, DestroyAPIView
from apps.order.models import Order
from api.user.serializers import order_serializers

class OrderListAPIView(ListAPIView):
    queryset = Order.objects.all()
    serializer_class = order_serializers.OrderListSerializer

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)

class OrderCreateAPIView(CreateAPIView):
    queryset = Order.objects.all()
    serializer_class = order_serializers.OrderListSerializer

class OrderUpdateAPIView(UpdateAPIView):
    queryset = Order.objects.all()
    serializer_class = order_serializers.OrderListSerializer

class OrderDeleteAPIView(DestroyAPIView):
    queryset = Order.objects.all()
    serializer_class = order_serializers.OrderListSerializer