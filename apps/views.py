from rest_framework.generics import CreateAPIView

from apps.models import User


class Register(CreateAPIView):
    queryset = User.objects.all()

