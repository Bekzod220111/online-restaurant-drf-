from django.urls import include, path
from rest_framework.routers import DefaultRouter
from api.user.views.food_category_views import FoodCategoryListAPIView, FoodCategoryCreateAPIView, FoodCategoryUpdateAPIView, FoodCategoryDeleteAPIView
from api.user.views.food_views import  FoodListAPIView, FoodCreateAPIView, FoodUpdateAPIView, FoodDeleteAPIView
from api.user.views.cart_views import  CartListAPIView, CartCreateAPIView, CartUpdateAPIView, CartDeleteAPIView
from api.user.views.order_views import  OrderListAPIView, OrderCreateAPIView, OrderUpdateAPIView, OrderDeleteAPIView

router = DefaultRouter()
router.include_root_view = False


urlpatterns = [
    path('categories/', FoodCategoryListAPIView.as_view(), name='category-list'),
    path('categories/create/', FoodCategoryCreateAPIView.as_view(), name='category-create'),
    path('categories/update/<int:pk>/', FoodCategoryUpdateAPIView.as_view(), name='category-update'),
    path('categories/delete/<int:pk>/', FoodCategoryDeleteAPIView.as_view(), name='category-delete'),

    path('food/', FoodListAPIView.as_view(), name='food-list'),
    path('food/create/', FoodCreateAPIView.as_view(), name='food-create'),
    path('food/update/<int:pk>/', FoodUpdateAPIView.as_view(), name='food-update'),
    path('food/delete/<int:pk>/', FoodDeleteAPIView.as_view(), name='food-delete'),

    path('cart/', CartListAPIView.as_view(), name='cart-list'),
    path('cart/create/', CartCreateAPIView.as_view(), name='cart-create'),
    path('cart/update/<int:pk>/', CartUpdateAPIView.as_view(), name='cart-update'),
    path('cart/delete/<int:pk>/', CartDeleteAPIView.as_view(), name='cart-delete'),

    path('order/', OrderListAPIView.as_view(), name='order-list'),
    path('order/create/', OrderCreateAPIView.as_view(), name='order-create'),
    path('order/update/<int:pk>/', OrderUpdateAPIView.as_view(), name='order-update'),
    path('order/delete/<int:pk>/', OrderDeleteAPIView.as_view(), name='order-delete'),
    
    # path('', include(router.urls)),
    # path('restaurant/', RestaurantViewset.as_view({'get': 'list','post':'create'}), name='restaurant-detail'),
]