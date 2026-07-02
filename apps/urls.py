from django.contrib import admin
from django.urls import path
from rest_framework_simplejwt.views import *

from apps.views import *

urlpatterns = [
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/register', RegisterCreateAPIView.as_view()),
    path('auth/login', LoginAPIView.as_view()),
    path('auth/logout', LogoutAPIView.as_view()),
    path('auth/prfile', ProfileAPIView.as_view()),
    path('restaurants', RestaurantCreateAPIView.as_view()),
    path('restaurants', RestaurantsListAPIView.as_view()),
    path('restaurants/detail/<int:id>', RestaurantDetailAPIView.as_view()),
    path('restaurants/<int:id>', RestaurantUpdateAPIView.as_view()),
    path('restaurants/<int:id>/menu', RestaurantMenuAPIView.as_view()),
    path('menu/categories', MenuCategoryAPIView.as_view()),
    path('menu/items', MenuItemsAPIView.as_view()),
    path('menu/items', MenuItemCreateAPIView.as_view()),
    path('menu/items/detail/<int:id>', MenuItemsDetailAPIView.as_view()),
    path('menu/items/<int:id>', MenuItemUpdateAPIView.as_view()),
    path('orders/detail/<int:id>', OrderDetailAPIView.as_view()),
    path('orders/<int:id>', OrderUpdateAPIView.as_view()),
    path('orders/<int:id>/status', OrderStatusUpdateAPIView.as_view()),
    path('orders/user/<int:id>', UserOrderListView.as_view()),
    path('orders/restaurant/<int:id>', RestaurantOrderListView.as_view()),
    path('orders', OrderCreateAPIView.as_view()),
    path('payment', PaymentCreateAPIView.as_view()),
    path('payment/order/<int:id>', PaymentOrderAPIView.as_view()),
    path('payment/<int:id>/status', PaymentOrderAPIView.as_view()),
    # path('payment', PaymentAPIView.as_view()),
]
