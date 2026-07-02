from rest_framework.fields import CharField
from rest_framework.serializers import ModelSerializer, Serializer
from .models import User, Restaurants, MenuItems, Orders, OrderItems, Payments


class RegisterSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = ['name', 'phone_number', 'office_address', 'password']

    def create(self, validated_data):
        password = validated_data.pop('password', None)
        user = super().create(validated_data)
        if password:
            user.set_password(password)
            user.save()
        return user


class LoginSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = ['phone_number', 'password']


class LogoutSerializer(Serializer):
    refresh = CharField(max_length=555, required=True)


class RestaurantSerializer(ModelSerializer):
    class Meta:
        model = Restaurants
        fields = '__all__'


class ProfileSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = ['name', 'phone_number', 'office_address', 'password']
        extra_kwargs = {'password': {'write_only': True}}

        def update(self, instance, validated_data):
            password = validated_data.pop('password', None)
            instance = super().update(instance, validated_data)

            if password:
                instance.set_password(password)
                instance.save()

            return instance


class MenuItemSerializer(ModelSerializer):
    class Meta:
        model = MenuItems
        fields = [
            'id', 'restaurant',
            'name', 'desc', 'price', 'category',
            'image_url', 'is_active'
        ]


class MenuCategorySerializer(ModelSerializer):
    class Meta:
        model = MenuItems
        fields = ['id', 'category']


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


class OrderStatusSerializer(ModelSerializer):
    class Meta:
        model = Orders
        fields = ['id', 'status']


class PaymentSerializer(ModelSerializer):
    class Meta:
        model = Payments
        fields = [
            'id', 'order',
            'amount', 'status', 'payment_method',
            'transaction_id', 'created_at'
        ]


class PaymentStatusSerializer(ModelSerializer):
    class Meta:
        model = Payments
        fields = [
            'id', 'status'
        ]
