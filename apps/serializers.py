from rest_framework.serializers import ModelSerializer

from .models import User, Restaurants, MenuItems, Orders, OrderItems, Payments


class RegisterSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'name', 'phone_number', 'role', 'office_address']


class RestaurantSerializer(ModelSerializer):
    class Meta:
        model = Restaurants
        fields = '__all__'


class MenuItemSerializer(ModelSerializer):
    class Meta:
        model = MenuItems
        fields = [
            'id', 'restaurant',
            'name', 'desc', 'price', 'category',
            'image_url', 'is_active'
        ]


class OrderItemSerializer(ModelSerializer):
    class Meta:
        model = OrderItems
        fields = [
            'id', 'order', 'menu_item',
            'quanty', 'price', 'special_notes', 'created_at'
        ]


class OrderSerializer(ModelSerializer):
    class Meta:
        model = Orders
        fields = [
            'id', 'user', 'restaurants',
            'total_amount', 'status', 'delivery_address',
            'delivery_time', 'special_instructions',
            'created_at', 'updated_at'
        ]


class OrderCreateSerializer(ModelSerializer):
    class Meta:
        model = Orders
        fields = [
            'user', 'restaurants', 'total_amount', 'status',
            'delivery_address', 'delivery_time', 'special_instructions'
        ]


class PaymentSerializer(ModelSerializer):
    class Meta:
        model = Payments
        fields = [
            'id', 'order',
            'amount', 'status', 'payment_method',
            'transaction_id', 'created_at'
        ]
