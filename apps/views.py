from django.contrib.auth.hashers import check_password
from django.db.models import Model
from django.http import JsonResponse
from rest_framework import status
from rest_framework.generics import CreateAPIView, ListAPIView, ListCreateAPIView, RetrieveDestroyAPIView, \
    RetrieveUpdateAPIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.tokens import RefreshToken

from apps.models import User, Restaurants, MenuItems
from apps.serializers import RegisterSerializer, RestaurantSerializer, LoginSerializer, LogoutSerializer, \
    ProfileSerializer, MenuItemSerializer, MenuCategorySerializer


class RegisterCreateAPIView(CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


class LoginAPIView(APIView):
    serializer_class = LoginSerializer

    def post(self, request):
        phone_number = request.POST.get('phone_number')
        password = request.POST.get('password')
        user_data = User.objects.filter(phone_number=phone_number).first()
        if user_data and check_password(password, user_data.password):
            return Response({"message": "Login mufaqiyatli"}, status=status.HTTP_200_OK)
        return Response({"message": "Parol yoki login xato"}, status=status.HTTP_401_UNAUTHORIZED)


class RestaurantCreateAPIView(ListCreateAPIView):
    queryset = Restaurants.objects.all()
    serializer_class = RestaurantSerializer


class LogoutAPIView(APIView):
    serializer_class = LogoutSerializer

    def post(self, request):
        refresh_token = request.data['refresh_token']
        token = RefreshToken(refresh_token)
        token.blacklist()
        return Response({"message": "Tizimdan chiqding"}, status=status.HTTP_200_OK)


class ProfileAPIView(APIView):
    serializer_class = ProfileSerializer
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]

    def get(self, request):
        serializer = self.serializer_class(request.user)
        return Response(serializer.data)

    def put(self, request):
        serializer = self.serializer_class(request.user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)


class RestaurantsListAPIView(ListAPIView):
    queryset = Restaurants.objects.all()
    serializer_class = RestaurantSerializer


class RestaurantDetailAPIView(RetrieveDestroyAPIView):
    queryset = Restaurants.objects.all()
    serializer_class = RestaurantSerializer
    lookup_url_kwarg = 'id'


class RestaurantUpdateAPIView(RetrieveUpdateAPIView):
    queryset = Restaurants.objects.all()
    serializer_class = RestaurantSerializer
    lookup_url_kwarg = 'id'


class RestaurantMenuAPIView(ListAPIView):
    serializer_class = MenuItemSerializer

    def get_queryset(self):
        res_id = self.kwargs['id']
        res_data = MenuItems.objects.filter(restaurant=res_id)
        return res_data


class MenuCategoryAPIView(ListAPIView):
    queryset = MenuItems.objects.all()
    serializer_class = MenuCategorySerializer


class MenuItemsAPIView(ListAPIView):
    queryset = MenuItems.objects.all()
    serializer_class = MenuItemSerializer


class MenuItemsDetailAPIView(RetrieveDestroyAPIView):
    queryset = MenuItems.objects.all()
    serializer_class = MenuItemSerializer
    lookup_url_kwarg = 'id'


class MenuItemCreateAPIView(ListCreateAPIView):
    queryset = MenuItems.objects.all()
    serializer_class = MenuItemSerializer


class MenuItemUpdateAPIView(RetrieveUpdateAPIView):
    queryset = MenuItems.objects.all()
    serializer_class = MenuItemSerializer
    lookup_url_kwarg = 'id'
