from uuid import uuid4

from django.contrib.auth.base_user import BaseUserManager
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import AbstractUser
from django.db.models import CharField, Model, ForeignKey, CASCADE, ImageField
from django.db.models.enums import TextChoices
from django.db.models.fields import TextField, SmallIntegerField, BooleanField, DateTimeField, DecimalField, UUIDField


class CustomUserManager(BaseUserManager):
    def _create_user(self, phone_number, password, **extra_fields):
        if not phone_number:
            raise ValueError("Phone number kiritilishi shart")

        user = self.model(phone_number=phone_number, **extra_fields)
        user.password = make_password(password)
        user.save(using=self._db)
        return user

    def create_user(self, phone_number, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", False)
        extra_fields.setdefault("is_superuser", False)

        return self._create_user(phone_number, password, **extra_fields)

    def create_superuser(self, phone_number, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser uchun is_staff=True bo‘lishi kerak")

        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser uchun is_superuser=True bo‘lishi kerak")

        return self._create_user(phone_number, password, **extra_fields)


class User(AbstractUser):
    class RoleType(TextChoices):
        EMPLOYEE = 'employee', 'Employee',
        CHEF = 'chef', "Chef",
        DELIVERY = 'delivery', 'Delivery',
        ADMIN = 'admin', 'Admin'

    name = CharField(max_length=155)
    role = CharField(max_length=55, choices=RoleType.choices)
    office_address = TextField()
    username = None
    phone_number = CharField(max_length=20, unique=True)
    USERNAME_FIELD = "phone_number"
    REQUIRED_FIELDS = []
    objects = CustomUserManager()


class Restaurants(Model):
    name = CharField(max_length=155)
    desc = TextField()
    phone = CharField(max_length=55)
    address = TextField()
    working_hours = SmallIntegerField()
    is_active = BooleanField(default=True)
    created_at = DateTimeField(auto_now_add=True)


class MenuItems(Model):
    restaurant = ForeignKey(Restaurants, on_delete=CASCADE)
    name = CharField(max_length=155)
    desc = TextField()
    price = DecimalField(max_digits=17, decimal_places=2, default=0)
    category = CharField(max_length=155)
    image_url = ImageField(upload_to='menuitems/')
    created_at = DateTimeField(auto_now_add=True)
    is_active = BooleanField(default=True)


class Orders(Model):
    class StatusType(TextChoices):
        PENDING = 'pending', 'Pending'
        CONFIRMED = 'confirmed', 'Confirmed'
        PREPARING = 'preparing', 'Preparing'
        READY = 'ready', 'Ready'
        DELIVERING = 'delivering', 'Delivering'
        DELIVERED = 'delivered', 'Delivered'
        CANCELLED = 'cancelled', 'Cancelled'

    user = ForeignKey(User, on_delete=CASCADE)
    restaurants = ForeignKey(Restaurants, on_delete=CASCADE)
    total_amount = DecimalField(max_digits=17, decimal_places=2)
    status = CharField(max_length=155, choices=StatusType.choices)
    delivery_address = TextField()
    delivery_time = CharField(max_length=55)
    special_instructions = TextField()
    created_at = DateTimeField(auto_now_add=True)
    updated_at = DateTimeField(auto_now=True)


class OrderItems(Model):
    order = ForeignKey(Orders, on_delete=CASCADE)
    menu_item = ForeignKey(MenuItems, on_delete=CASCADE)
    quanty = SmallIntegerField()
    price = DecimalField(max_digits=17, decimal_places=2, default=0.0)
    special_notes = TextField()
    created_at = DateTimeField(auto_now_add=True)


class Payments(Model):
    class PaymentMethod(TextChoices):
        CASH = 'cash', 'Cash'
        CARD = 'card', 'Card'
        ONLINE = 'online', 'Online'

    class StatusType(TextChoices):
        PENDING = 'pending', 'Pending'
        COMPLETED = 'completed', 'Completed'
        FAILED = 'failed', 'Failed'

    order = ForeignKey(Orders, on_delete=CASCADE)
    amount = DecimalField(max_digits=17, decimal_places=2, default=0.0)
    status = CharField(max_length=155, choices=StatusType.choices)
    payment_method = CharField(max_length=155, choices=PaymentMethod.choices)
    transaction_id = UUIDField(
        default=uuid4,
        editable=False,
        unique=True
    )
    created_at = DateTimeField(auto_now_add=True)
